"""The agent itself, as a LangGraph state machine.

    check_brief -> cache_lookup -> retrieve -> enough_evidence? -> generate -> validate -> finish
         |              |                          |                              |
     (clarify)      (cache hit)              (insufficient)                (retry once)

Every arrow is decided by ordinary Python in the route_* functions below.
The model is only used inside `generate`, and its output is checked in `validate`.
"""
from __future__ import annotations

import json
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from .config import CACHE_DIR, canonical_json, settings, sha256, snapshot_dir
from .index import Snapshot
from .nvidia import _DiskCache
from .prompts import ANSWER_SCHEMA, SYSTEM, user_prompt
from .retrieve import retrieve
from .schemas import Brief, Claim, Evidence, FinalAnswer, ModelAnswer
from .validate import validate


class State(TypedDict, total=False):
    brief: Brief
    fingerprint: dict
    cache_key: str
    evidence: list[Evidence]
    trace: dict
    draft: ModelAnswer
    claims: list[Claim]
    withheld: list[dict]
    attempts: int
    answer: FinalAnswer


class Agent:
    def __init__(self, llm=None, snapshot: Snapshot | None = None, answer_cache=None):
        self.llm = llm
        self.snap = snapshot or Snapshot(snapshot_dir())
        self.answers = answer_cache or _DiskCache(CACHE_DIR / "answers.sqlite")
        self.graph = self._build()

    # ----- fingerprint: everything that can change an answer -----
    def fingerprint(self, brief: Brief) -> dict:
        s = settings()
        return {
            "brief": brief.model_dump(),
            "snapshot": self.snap.id,
            "workflow_version": s["workflow_version"],
            "prompt_version": s["prompt_version"],
            "models": {k: s["nvidia"][k] for k in ("chat_model", "embed_model", "rerank_model")},
            "generation": {k: s["nvidia"][k] for k in ("temperature", "top_p", "seed", "max_tokens", "thinking")},
            "retrieval": s["retrieval"],
        }

    # ----- nodes -----
    def check_brief(self, state: State) -> State:
        brief = state["brief"].normalised()
        fp = self.fingerprint(brief)
        return {"brief": brief, "fingerprint": fp, "cache_key": sha256(canonical_json(fp)), "attempts": 0}

    def cache_lookup(self, state: State) -> State:
        hit = self.answers.get(state["cache_key"])
        if hit:
            ans = FinalAnswer(**hit)
            ans.from_cache = True
            return {"answer": ans}
        return {}

    def do_retrieve(self, state: State) -> State:
        ev, trace = retrieve(self.snap, state["brief"], self.llm)
        return {"evidence": ev, "trace": trace}

    def generate(self, state: State) -> State:
        feedback = ""
        if state.get("withheld"):
            feedback = "\n".join(f"- {w['claim']}: {w['reason']}" for w in state["withheld"])
        raw = self.llm.chat_json(SYSTEM, user_prompt(state["brief"], state["evidence"], feedback), ANSWER_SCHEMA)
        return {"draft": ModelAnswer(**raw), "attempts": state.get("attempts", 0) + 1}

    def do_validate(self, state: State) -> State:
        kept, withheld = validate(state["draft"].claims, state["evidence"])
        return {"claims": kept, "withheld": withheld}

    def finish(self, state: State) -> State:
        if state.get("answer"):            # clarification or cache hit already set it
            return {}
        facts = [c for c in state.get("claims", []) if c.type == "fact"]
        min_ev = settings()["retrieval"]["min_evidence"]
        if len(state.get("evidence", [])) < min_ev:
            status, summary = "insufficient_evidence", "The approved reports do not cover this question well enough to answer it."
        elif state["draft"].coverage == "none":
            status, summary = "insufficient_evidence", "The approved reports do not answer this question."
            state = {**state, "claims": []}
        elif not facts:
            status, summary = "insufficient_evidence", "No claim could be verified against the cited report pages."
        elif state.get("withheld") or state["draft"].gaps or state["draft"].coverage == "partial":
            status, summary = "partial", state["draft"].summary
        else:
            status, summary = "answered", state["draft"].summary
        used = sorted({e for c in state.get("claims", []) for e in c.evidence_ids}, key=lambda x: int(x[1:]))
        ans = FinalAnswer(
            status=status, brief=state["brief"], summary=summary, claims=state.get("claims", []),
            withheld=state.get("withheld", []), gaps=state["draft"].gaps if state.get("draft") else [],
            evidence=[e for e in state.get("evidence", []) if e.evidence_id in used],
            retrieved=[e.chunk_id for e in state.get("evidence", [])],
            notes=list(state.get("trace", {}).get("degraded", [])),
            fingerprint=state["fingerprint"],
        )
        if status in ("answered", "partial") and not ans.notes:   # only store verified, full-quality answers
            self.answers.put(state["cache_key"], json.loads(ans.model_dump_json()))
        return {"answer": ans}

    def clarify(self, state: State) -> State:
        return {"answer": FinalAnswer(
            status="needs_clarification", brief=state["brief"], fingerprint=state["fingerprint"],
            clarification="Please describe the question in a bit more detail, for example the audience, "
                          "the format (film or series, theatre or OTT) and what decision you are making.")}

    # ----- routing: plain Python decides every branch -----
    @staticmethod
    def route_brief(state: State) -> str:
        return "clarify" if len(state["brief"].question.split()) < 3 else "cache_lookup"

    @staticmethod
    def route_cache(state: State) -> str:
        return "finish" if state.get("answer") else "retrieve"

    @staticmethod
    def route_evidence(state: State) -> str:
        return "generate" if len(state["evidence"]) >= settings()["retrieval"]["min_evidence"] else "finish"

    @staticmethod
    def route_validate(state: State) -> str:
        no_facts = not any(c.type == "fact" for c in state["claims"])
        return "generate" if (no_facts and state["withheld"] and state["attempts"] < 2) else "finish"

    def _build(self):
        g = StateGraph(State)
        g.add_node("check_brief", self.check_brief)
        g.add_node("clarify", self.clarify)
        g.add_node("cache_lookup", self.cache_lookup)
        g.add_node("retrieve", self.do_retrieve)
        g.add_node("generate", self.generate)
        g.add_node("validate", self.do_validate)
        g.add_node("finish", self.finish)
        g.add_edge(START, "check_brief")
        g.add_conditional_edges("check_brief", self.route_brief, ["clarify", "cache_lookup"])
        g.add_edge("clarify", END)
        g.add_conditional_edges("cache_lookup", self.route_cache, ["finish", "retrieve"])
        g.add_conditional_edges("retrieve", self.route_evidence, ["generate", "finish"])
        g.add_edge("generate", "validate")
        g.add_conditional_edges("validate", self.route_validate, ["generate", "finish"])
        g.add_edge("finish", END)
        return g.compile()

    def ask(self, brief: Brief) -> FinalAnswer:
        return self.graph.invoke({"brief": brief})["answer"]


def render_markdown(ans: FinalAnswer) -> str:
    """Deterministic formatting: same FinalAnswer -> same text."""
    if ans.status == "needs_clarification":
        return f"**I need a bit more detail.** {ans.clarification}"
    label = {"answered": "Answered", "partial": "Partly answered",
             "insufficient_evidence": "Not enough evidence", "error": "Error"}[ans.status]
    out = [f"**Status: {label}**" + (" (saved answer)" if ans.from_cache else ""), "", ans.summary, ""]
    if ans.notes:
        out += ["> Note: " + "; ".join(ans.notes) + ". This answer may differ from a normal run and was not saved.", ""]
    facts = [c for c in ans.claims if c.type == "fact"]
    ideas = [c for c in ans.claims if c.type == "creative_hypothesis"]
    if facts:
        out.append("### What the reports say")
        out += [f"- {c.text} " + " ".join(f"[{e}]" for e in c.evidence_ids) for c in facts]
    if ideas:
        out += ["", "### Creative hypotheses (ideas to test, not facts)"]
        out += [f"- {c.text} " + " ".join(f"[{e}]" for e in c.evidence_ids) + f"\n  - *How to test:* {c.how_to_test}"
                for c in ideas]
    if ans.gaps:
        out += ["", "### Gaps in the evidence"] + [f"- {g}" for g in ans.gaps]
    if ans.evidence:
        out += ["", "### Sources"]
        out += [f"- **[{e.evidence_id}]** {e.title}, {e.publisher} ({e.year}), page {e.page}"
                + (" (public highlights)" if e.kind == "public_highlights" else "")
                + (f". [link]({e.url}#page={e.page})" if e.url.endswith(".pdf") else f". [link]({e.url})")
                for e in ans.evidence]
    if ans.withheld:
        out += ["", f"<details><summary>{len(ans.withheld)} claim(s) withheld by the citation checker</summary>", ""]
        out += [f"- {w['claim']} ({w['reason']})" for w in ans.withheld] + ["", "</details>"]
    out += ["", f"<sub>snapshot {ans.fingerprint.get('snapshot','')} · workflow {ans.fingerprint.get('workflow_version','')} · "
                f"prompt {ans.fingerprint.get('prompt_version','')}</sub>"]
    return "\n".join(out)
