import hashlib
import re
from pathlib import Path

import numpy as np
import pytest

from media_agent import corpus
from media_agent.index import Snapshot, build_snapshot

FIX = Path(__file__).parent / "fixtures"


class FakeLLM:
    """Deterministic stand-in for NVIDIA Build so tests need no key or network."""

    def __init__(self, answer=None):
        self.answer = answer
        self.chat_calls = 0

    def embed(self, texts, input_type):
        out = np.zeros((len(texts), 64), dtype=np.float32)
        for i, t in enumerate(texts):
            for w in re.findall(r"\w+", t.lower()):
                out[i, int(hashlib.md5(w.encode()).hexdigest(), 16) % 64] += 1
        return out

    def rerank(self, query, passages):
        q = set(re.findall(r"\w+", query.lower()))
        return [float(len(q & set(re.findall(r"\w+", p.lower())))) for p in passages]

    def chat_json(self, system, user, schema):
        self.chat_calls += 1
        return self.answer(user) if callable(self.answer) else self.answer


@pytest.fixture
def snap(tmp_path):
    build_snapshot("t1", llm=FakeLLM(), catalogue_path=FIX / "catalogue.csv",
                   raw_dir=FIX / "raw", out_root=tmp_path)
    return Snapshot(tmp_path / "t1")


@pytest.fixture
def fake():
    return FakeLLM
