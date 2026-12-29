"""Citation checks done in plain code, not by a model.

A fact claim survives only if:
  * it cites at least one evidence ID,
  * every cited ID was actually retrieved for this question,
  * every number in the claim appears in the cited text (so the model cannot invent figures).
    The only exception is the year of the cited report: its publication year and any year in
    its title, so a fact can say "according to the 2026 report".
Creative hypotheses must cite the evidence that motivated them and say how to test them.
"""
from __future__ import annotations

import re

from .schemas import Claim, Evidence

_NUM = re.compile(r"\d+(?:[.,]\d+)*")


_YEAR = re.compile(r"\b(?:19|20)\d{2}\b")


def _report_years(e: Evidence) -> set[str]:
    return {str(e.year), *_YEAR.findall(e.title)}


def _numbers(text: str) -> set[str]:
    return {n.replace(",", "") for n in _NUM.findall(text)}


def check_claim(claim: Claim, evidence: dict[str, Evidence]) -> str | None:
    """Return None if the claim passes, else the reason it was withheld."""
    if not claim.evidence_ids:
        return "no citation"
    unknown = [e for e in claim.evidence_ids if e not in evidence]
    if unknown:
        return f"cites evidence that was not retrieved: {unknown}"
    if claim.type == "fact":
        cited_nums = set().union(*(_numbers(evidence[e].text) | _report_years(evidence[e])
                                   for e in claim.evidence_ids))
        missing = sorted(n for n in _numbers(claim.text) if n not in cited_nums)
        if missing:
            return f"numbers not found in cited pages: {missing}"
    if claim.type == "creative_hypothesis" and not claim.how_to_test.strip():
        return "creative hypothesis has no way to test it"
    return None


def unbacked_numbers(summary: str, question: str, facts: list[Claim], evidence: list[Evidence]) -> list[str]:
    """Numbers in the summary that are neither in a fact, a cited passage nor the question."""
    cited = {e for c in facts for e in c.evidence_ids}
    known = _numbers(question).union(*(_numbers(c.text) for c in facts),
                                     *(_numbers(e.text) | _report_years(e) for e in evidence if e.evidence_id in cited))
    return sorted(_numbers(summary) - known)


# Words that carry no finding of their own. "not", "fell" and the like are not here on purpose.
_FILLER = set("""a an the of in on at to for from by with and or as is are was were be been being has have had it its
this that these those which who their there due more most higher also than via i e according report reports per show
shows showing indicate indicates indicating led lead leads leading drive drives driving driven result results resulting
estimated defined vis""".split())


def _content(text: str) -> set[str]:
    words = {w for w in re.findall(r"\w+", _NUM.sub(" ", text.lower())) if w not in _FILLER}
    return {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in words}


def without_repeats(claims: list[Claim]) -> list[Claim]:
    """Leave out a fact when another fact says all of it: every number and every word of content."""
    facts = [(c, _content(c.text), _numbers(c.text)) for c in claims if c.type == "fact"]
    repeated = set()
    for i, (_, words, numbers) in enumerate(facts):
        for j, (_, other_words, other_numbers) in enumerate(facts):
            if i == j or j in repeated or not words or not (words <= other_words and numbers <= other_numbers):
                continue
            if (words, numbers) != (other_words, other_numbers) or j < i:     # of two equal facts, keep the first
                repeated.add(i)
                break
    gone = {id(facts[i][0]) for i in repeated}
    return [c for c in claims if id(c) not in gone]


def validate(claims: list[Claim], evidence: list[Evidence]) -> tuple[list[Claim], list[dict]]:
    ev = {e.evidence_id: e for e in evidence}
    kept, withheld = [], []
    for c in claims:
        # stable, de-duplicated citation order: E1 before E2
        c = c.model_copy(update={"evidence_ids": sorted(set(c.evidence_ids), key=lambda x: int(x[1:]) if x[1:].isdigit() else 10**6)})
        reason = check_claim(c, ev)
        if reason:
            withheld.append({"claim": c.text, "reason": reason})
        else:
            kept.append(c)
    # fixed order: facts by their first cited passage, then hypotheses the same way
    def order(c: Claim):
        first = c.evidence_ids[0][1:] if c.evidence_ids else ""
        return (c.type != "fact", int(first) if first.isdigit() else 10**6)
    return sorted(kept, key=order), withheld
