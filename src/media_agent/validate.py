"""Citation checks done in plain code, not by a model.

A fact claim survives only if:
  * it cites at least one evidence ID,
  * every cited ID was actually retrieved for this question,
  * every number in the claim appears in the cited text (so the model cannot invent figures).
Creative hypotheses must cite the evidence that motivated them and say how to test them.
"""
from __future__ import annotations

import re

from .schemas import Claim, Evidence

_NUM = re.compile(r"\d+(?:[.,]\d+)*")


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
        cited_nums = set().union(*(_numbers(evidence[e].text) for e in claim.evidence_ids))
        missing = sorted(n for n in _numbers(claim.text) if n not in cited_nums)
        if missing:
            return f"numbers not found in cited pages: {missing}"
    if claim.type == "creative_hypothesis" and not claim.how_to_test.strip():
        return "creative hypothesis has no way to test it"
    return None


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
