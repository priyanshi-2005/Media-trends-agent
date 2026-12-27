import hashlib
import re
from pathlib import Path

import numpy as np
import pytest

from media_agent import corpus
from media_agent.index import Snapshot, build_snapshot

FIX = Path(__file__).parent / "fixtures"


class FakeEmbedder:
    """Deterministic stand-in for the open-source search model, so tests never download it."""

    id = {"model": "test/fake-embedder", "revision": "0", "file": "none", "sha256": "0", "dimensions": 64}

    def embed(self, texts, input_type):
        out = np.zeros((len(texts), 64), dtype=np.float32)
        for i, t in enumerate(texts):
            for w in re.findall(r"\w+", t.lower()):
                out[i, int(hashlib.md5(w.encode()).hexdigest(), 16) % 64] += 1
        return out


class FakeLLM:
    """Deterministic stand-in for NVIDIA Build so tests need no key or network."""

    def __init__(self, pick=None, write=None):
        self.pick = pick        # list of picks, used in turn: (coverage, [words the snippet must contain])
        self.write = write      # function: {snippet_id: snippet text} -> the written answer
        self.pick_calls = self.write_calls = 0

    def rerank(self, query, passages):
        q = set(re.findall(r"\w+", query.lower()))
        return [float(len(q & set(re.findall(r"\w+", p.lower())))) for p in passages]

    english = "Which genres do Hindi OTT series viewers prefer?"   # English version of a Hindi question
    report_words = ["genre preference", " content  choice of streaming viewers "]
    search_calls = 0

    def chat_json(self, system, user, schema):
        if "english" in schema["properties"]:
            self.search_calls += 1
            if isinstance(self.english, Exception):
                raise self.english
            return {"english": self.english, "report_words": self.report_words}
        if "snippet_ids" in schema["properties"]:
            coverage, words = self.pick[self.pick_calls % len(self.pick)]
            self.pick_calls += 1
            lines = re.findall(r"^\[(E\d+\.\d+)\] (.*)$", user, flags=re.M)
            return {"coverage": coverage, "snippet_ids": [i for i, text in lines if any(w in text for w in words)]}
        self.write_calls += 1
        chosen = schema["properties"]["facts"]["required"]
        texts = dict(re.findall(r"^\[(E\d+\.\d+)\] (.*)$", user, flags=re.M))
        return self.write({i: texts[i] for i in chosen})


@pytest.fixture
def snap(tmp_path):
    build_snapshot("t1", embedder=FakeEmbedder(), catalogue_path=FIX / "catalogue.csv",
                   raw_dir=FIX / "raw", out_root=tmp_path)
    return Snapshot(tmp_path / "t1")


@pytest.fixture
def fake():
    return FakeLLM


@pytest.fixture(autouse=True)
def no_model_download(monkeypatch):
    """Any Agent() made in a test uses the fake search model unless the test passes another one."""
    from media_agent import graph
    monkeypatch.setattr(graph, "shared_embedder", lambda: FakeEmbedder())
    monkeypatch.setattr(graph, "model_id", lambda: FakeEmbedder.id)
