"""Typed shapes for everything that moves through the agent.

Pydantic checks these at runtime, so a malformed model reply fails loudly
instead of slipping into an answer.
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

UserType = Literal["story_writer", "agency"]
Format = Literal["any", "film_theatrical", "film_ott", "series_ott", "tv"]


class Brief(BaseModel):
    """The confirmed question. Same brief + same snapshot => same evidence."""

    question: str = Field(min_length=3)
    user_type: UserType = "story_writer"
    format: Format = "any"
    audience: str = ""             # e.g. "18-24", "Tier 2 cities", "women 25-40"
    year_from: int = 2022
    year_to: int = 2026

    def normalised(self) -> "Brief":
        return self.model_copy(update={
            "question": " ".join(self.question.split()),
            "audience": " ".join(self.audience.lower().split()),
        })


class Chunk(BaseModel):
    """One page (or page part) of one report. The unit we search and cite."""

    chunk_id: str            # "<report_id>:p<page>:<n>" - stable across rebuilds
    report_id: str
    page: int                # 1-based PDF page
    page_to: int = 0         # last page, only when a passage joins the short pages of one ranking list
    text: str


def study_of(report_id: str) -> str:
    return report_id.removesuffix("-full")


class Report(BaseModel):
    report_id: str
    title: str
    publisher: str
    year: int
    url: str
    formats: list[str] = []
    language: str = "en"
    kind: str = "full_pdf"      # full_pdf | public_highlights (summary page of a paid report) | article
    status: str = "candidate"   # candidate | approved | excluded
    notes: str = ""
    file_url: str = ""          # where the file itself is, when url is a web page about the report
    pages: str = ""             # the pages to use, such as "69-95,135-143" (empty = all pages)

    @property
    def study(self) -> str:
        """The short web page and the complete file (-full) of one study count as one report."""
        return study_of(self.report_id)


class Evidence(BaseModel):
    evidence_id: str          # "E1", "E2"... short labels the model cites
    chunk_id: str
    report_id: str
    title: str
    publisher: str
    year: int
    page: int
    page_to: int = 0
    url: str
    text: str
    score: float
    kind: str = "full_pdf"

    @property
    def pages(self) -> str:
        """"page 4", or "pages 4 to 15" for a joined ranking list."""
        return f"pages {self.page} to {self.page_to}" if self.page_to > self.page else f"page {self.page}"


class Claim(BaseModel):
    text: str
    type: Literal["fact", "creative_hypothesis"]
    evidence_ids: list[str] = Field(default_factory=list)
    how_to_test: str = ""     # only for creative hypotheses


class ModelAnswer(BaseModel):
    """The written answer, after code has attached the citations."""

    summary: str
    claims: list[Claim]
    gaps: list[str] = Field(default_factory=list)


Status = Literal["answered", "partial", "insufficient_evidence", "needs_clarification", "error"]


class FinalAnswer(BaseModel):
    status: Status
    brief: Brief
    summary: str = ""
    claims: list[Claim] = Field(default_factory=list)
    withheld: list[dict] = Field(default_factory=list)   # claims dropped by the validator + reason
    gaps: list[str] = Field(default_factory=list)
    evidence: list[Evidence] = Field(default_factory=list)
    retrieved: list[str] = Field(default_factory=list)    # every passage shown to the model, in order
    selected: list[str] = Field(default_factory=list)     # snippets that won the vote, e.g. "E1.3"
    notes: list[str] = Field(default_factory=list)        # e.g. a search step was skipped because a service was down
    clarification: str = ""
    fingerprint: dict = Field(default_factory=dict)       # versions that produced this answer
    from_cache: bool = False
    search_question: str | None = None   # English version used for searching a Hindi or Hinglish question
    search_words: str | None = None      # words a report would use, also used only for searching
