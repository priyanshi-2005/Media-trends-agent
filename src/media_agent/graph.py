"""The agent itself, as a LangGraph state machine.

    check_brief -> cache_lookup -> understand -> retrieve -> select -> write -> validate -> finish
         |              |             |           |                   |
     (clarify)     (cache hit)    (too little) (nothing        (retry write once)
                                                answers it)

Every arrow is decided by ordinary Python in the route_* functions below.
The model only picks snippets in `select` (several times, code counts the votes) and
phrases them in `write`. Code attaches the citations, and `validate` checks the numbers and
the answer language (Hindi, Hinglish or English, the same as the question).
"""
from __future__ import annotations

import json
import sys
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from .config import CACHE_DIR, canonical_json, settings, sha256, snapshot_dir, word_list
from .embedder import model_id, shared_embedder
from .index import Snapshot
from .nvidia import _DiskCache
from .prompts import (SEARCH_SCHEMA, SEARCH_SYSTEM, SELECT_SCHEMA, SELECT_SYSTEM, WRITE_SYSTEM, answer_language,
                      in_language, search_prompt, select_prompt, write_prompt, write_schema)
from .retrieve import retrieve
from .schemas import Brief, Claim, Evidence, FinalAnswer, ModelAnswer
from .snippets import Snippet, split_evidence, tally
from .validate import unbacked_numbers, validate, without_repeats


def english_version(llm, question: str) -> str | None:
    """One plain English version of a Hindi or Hinglish question, used only for searching.
    Returns None for English questions or when the setting is off; raises if the model call fails."""
    if not settings()["retrieval"]["search_in_english"] or answer_language(question) == "English":
        return None
    raw = llm.chat_json(SEARCH_SYSTEM, search_prompt(question), SEARCH_SCHEMA)
    return " ".join(str(raw.get("english", "")).split()[:40]) or ""


class State(TypedDict, total=False):
    brief: Brief
    fingerprint: dict
    cache_key: str
    evidence: list[Evidence]
    trace: dict
    coverage: str
    selected: list[Snippet]
    draft: ModelAnswer
    claims: list[Claim]
    withheld: list[dict]
    wrong_language: bool
    wrong_numbers: list[str]      # numbers in the summary that no cited passage has
    attempts: int
    english: str | None
    english_failed: bool
    answer: FinalAnswer


class Agent:
    def __init__(self, llm=None, snapshot: Snapshot | None = None, answer_cache=None, embedder="shared"):
        self.llm = llm
        self.snap = snapshot or Snapshot(snapshot_dir())
        if embedder == "shared":       # the open-source search model, loaded once per process
            try:
                embedder = shared_embedder()
            except Exception as e:      # e.g. no internet on first start: keyword search still works
                print(f"WARNING: meaning search is off ({type(e).__name__}: {e})", file=sys.stderr)
                embedder = None
        self.embedder = embedder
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
            "search_prompt_version": s["search_prompt_version"],
            "models": {"chat_model": s["nvidia"]["chat_model"], "embedding": model_id(),
                       **({"rerank_model": s["nvidia"]["rerank_model"]} if s["retrieval"]["use_rerank"] else {})},
            "generation": {k: s["nvidia"][k] for k in ("temperature", "top_p", "seed", "max_tokens", "thinking")},
            "retrieval": s["retrieval"],
            "word_list": sha256(canonical_json(word_list())),
            "selection": s["selection"],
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

    def understand(self, state: State) -> State:
        """For Hindi and Hinglish questions: one plain English version, used only for searching."""
        try:
            english = english_version(self.llm, state["brief"].question)
            return {"english": english or None, "english_failed": english == ""}
        except Exception as e:   # search with the original question only
            print(f"WARNING: no English version of the question ({type(e).__name__}: {e})", file=sys.stderr)
            return {"english": None, "english_failed": True}

    def do_retrieve(self, state: State) -> State:
        ev, trace = retrieve(self.snap, state["brief"], self.llm, self.embedder, state.get("english"))
        if state.get("english_failed"):
            trace["english_query_failed"] = True
        return {"evidence": ev, "trace": trace}

    def select(self, state: State) -> State:
        """Ask the model several times which snippets answer the question; code keeps the majority."""
        cfg = settings()["selection"]
        snippets = split_evidence(state["evidence"])
        known = {s.snippet_id for s in snippets}
        prompt = select_prompt(state["brief"], state["evidence"], snippets)
        votes = []
        for left in reversed(range(cfg["votes"])):
            raw = self.llm.chat_json(SELECT_SYSTEM, prompt, SELECT_SCHEMA)
            ids = [i.strip("[] ") for i in raw.get("snippet_ids", [])]
            votes.append({"coverage": raw.get("coverage", "partial"), "snippet_ids": sorted({i for i in ids if i in known})})
            if left < cfg["votes_needed"] <= len(votes) and all(v == votes[0] for v in votes):
                break                      # full agreement: the remaining votes cannot change the result
        coverage, chosen = tally(votes, snippets, cfg["votes_needed"], cfg["max_facts"])
        return {"coverage": coverage if chosen else "none", "selected": chosen,
                "trace": {**state["trace"], "votes": votes}}

    def write(self, state: State) -> State:
        feedback = ""
        if state.get("withheld"):
            feedback = "\n".join(f"- {w['claim']}: {w['reason']}" for w in state["withheld"])
        if state.get("wrong_numbers"):
            feedback += f"\n- The summary has numbers that are not in the facts: {', '.join(state['wrong_numbers'])}. Use only numbers from the facts."
        if state.get("wrong_language"):
            feedback += f"\n- Write the summary, facts, ideas and gaps in {answer_language(state['brief'].question)}, not in English."
        chosen = state["selected"]
        raw = self.llm.chat_json(WRITE_SYSTEM, write_prompt(state["brief"], state["evidence"], chosen, feedback),
                                 write_schema(chosen))
        source = {s.snippet_id: s.evidence_id for s in chosen}
        claims = [Claim(text=raw["facts"][s.snippet_id], type="fact", evidence_ids=[s.evidence_id])
                  for s in chosen if raw["facts"].get(s.snippet_id, "").strip()]
        claims += [Claim(text=i["text"], type="creative_hypothesis", how_to_test=i["how_to_test"],
                         evidence_ids=[source[b] for b in i["based_on"] if b in source]) for i in raw["ideas"]]
        draft = ModelAnswer(summary=raw["summary"], claims=claims, gaps=raw["gaps"])
        return {"draft": draft, "attempts": state.get("attempts", 0) + 1}

    def do_validate(self, state: State) -> State:
        kept, withheld = validate(state["draft"].claims, state["evidence"])
        kept = without_repeats(kept)
        wrong = not in_language(state["draft"].summary, answer_language(state["brief"].question))
        facts = [c for c in kept if c.type == "fact"]
        numbers = unbacked_numbers(state["draft"].summary, state["brief"].question, facts, state["evidence"]) if facts else []
        return {"claims": kept, "withheld": withheld, "wrong_language": wrong, "wrong_numbers": numbers}

    def finish(self, state: State) -> State:
        if state.get("answer"):            # clarification or cache hit already set it
            return {}
        facts = [c for c in state.get("claims", []) if c.type == "fact"]
        min_ev = settings()["retrieval"]["min_evidence"]
        if len(state.get("evidence", [])) < min_ev:
            status, summary = "insufficient_evidence", "The approved reports do not cover this question well enough to answer it."
        elif state["coverage"] == "none":
            status, summary = "insufficient_evidence", "The approved reports do not answer this question."
        elif not facts:
            status, summary = "insufficient_evidence", "No claim could be verified against the cited report pages."
        elif state.get("withheld") or state["coverage"] == "partial":
            status, summary = "partial", state["draft"].summary
        else:
            status, summary = "answered", state["draft"].summary
        if state.get("wrong_numbers") and status in ("answered", "partial"):
            summary = facts[0].text        # still wrong after one rewrite: show a checked fact instead
        used = sorted({e for c in state.get("claims", []) for e in c.evidence_ids}, key=lambda x: int(x[1:]))
        ans = FinalAnswer(
            status=status, brief=state["brief"], summary=summary, claims=state.get("claims", []),
            withheld=state.get("withheld", []), gaps=state["draft"].gaps if state.get("draft") else [],
            evidence=[e for e in state.get("evidence", []) if e.evidence_id in used],
            retrieved=[e.chunk_id for e in state.get("evidence", [])],
            selected=[s.snippet_id for s in state.get("selected", [])],
            notes=list(state.get("trace", {}).get("degraded", [])),
            search_question=state.get("english"),
            fingerprint=state["fingerprint"],
        )
        full_quality = not ans.notes and not state.get("english_failed")
        if status in ("answered", "partial") and full_quality:   # only store verified, full-quality answers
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
        return "finish" if state.get("answer") else "understand"

    @staticmethod
    def route_evidence(state: State) -> str:
        return "select" if len(state["evidence"]) >= settings()["retrieval"]["min_evidence"] else "finish"

    @staticmethod
    def route_select(state: State) -> str:
        return "finish" if state["coverage"] == "none" else "write"

    @staticmethod
    def route_validate(state: State) -> str:
        no_facts = not any(c.type == "fact" for c in state["claims"])
        write_again = (no_facts and state["withheld"]) or state["wrong_language"] or state["wrong_numbers"]
        return "write" if write_again and state["attempts"] < 2 else "finish"

    def _build(self):
        g = StateGraph(State)
        g.add_node("check_brief", self.check_brief)
        g.add_node("clarify", self.clarify)
        g.add_node("cache_lookup", self.cache_lookup)
        g.add_node("understand", self.understand)
        g.add_node("retrieve", self.do_retrieve)
        g.add_node("select", self.select)
        g.add_node("write", self.write)
        g.add_node("validate", self.do_validate)
        g.add_node("finish", self.finish)
        g.add_edge(START, "check_brief")
        g.add_conditional_edges("check_brief", self.route_brief, ["clarify", "cache_lookup"])
        g.add_edge("clarify", END)
        g.add_conditional_edges("cache_lookup", self.route_cache, ["finish", "understand"])
        g.add_edge("understand", "retrieve")
        g.add_conditional_edges("retrieve", self.route_evidence, ["select", "finish"])
        g.add_conditional_edges("select", self.route_select, ["write", "finish"])
        g.add_edge("write", "validate")
        g.add_conditional_edges("validate", self.route_validate, ["write", "finish"])
        g.add_edge("finish", END)
        return g.compile()

    def ask(self, brief: Brief) -> FinalAnswer:
        return self.graph.invoke({"brief": brief})["answer"]

    def stream(self, brief: Brief):
        """Same as ask(), but yields the name of each step as it finishes, then ("done", answer).

        The web page uses this to show which step is running."""
        answer = None
        for update in self.graph.stream({"brief": brief}, stream_mode="updates"):
            for step, out in update.items():
                if out and out.get("answer") is not None:
                    answer = out["answer"]
                yield step, None
        yield "done", answer


def render_markdown(ans: FinalAnswer) -> str:
    """Deterministic formatting: same FinalAnswer -> same text."""
    if ans.status == "needs_clarification":
        return f"**I need a bit more detail.** {ans.clarification}"
    label = {"answered": "Answered", "partial": "Partly answered",
             "insufficient_evidence": "Not enough evidence", "error": "Error"}[ans.status]
    out = [f"**Status: {label}**" + (" (saved answer)" if ans.from_cache else ""), "", ans.summary, ""]
    if ans.notes:
        skipped = " and ".join(n.split(" skipped")[0] for n in ans.notes)
        out += [f"> Note: {skipped} {"were" if len(ans.notes) > 1 else "was"} not available for this answer, so it used a simpler search. "
                "It may differ from a normal run and was not saved.", "",
                "<details><summary>Technical details</summary>", ""] + [f"- {n}" for n in ans.notes] + ["", "</details>", ""]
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
        out += [f"- **[{e.evidence_id}]** {e.title}, {e.publisher} ({e.year}), {e.pages}"
                + {"public_highlights": " (public highlights)", "article": " (article)"}.get(e.kind, "")
                + (f". [link]({e.url}#page={e.page})" if e.url.endswith(".pdf") else f". [link]({e.url})")
                for e in ans.evidence]
    if ans.withheld:
        out += ["", f"<details><summary>{len(ans.withheld)} claim(s) withheld by the citation checker</summary>", ""]
        out += [f"- {w['claim']} ({w['reason']})" for w in ans.withheld] + ["", "</details>"]
    out += ["", f"<sub>snapshot {ans.fingerprint.get('snapshot','')} · workflow {ans.fingerprint.get('workflow_version','')} · "
                f"prompt {ans.fingerprint.get('prompt_version','')}</sub>"]
    return "\n".join(out)
