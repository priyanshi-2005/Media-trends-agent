"""Thin wrapper around NVIDIA Build (the hosted NIM API).

Three calls are used:
  * embed()   - turns text into a vector of numbers so we can search "by meaning".
  * rerank()  - scores how well each passage answers the question.
  * chat_json() - asks the LLM for an answer that MUST match a JSON schema.

Embeddings and rerank scores are cached on disk, keyed by model + input.
A second run with the same input never calls the API again, so it cannot drift.
"""
from __future__ import annotations

import json
import os
import sqlite3
import threading
import time
from typing import Protocol

import numpy as np
import requests

from .config import CACHE_DIR, canonical_json, settings, sha256


class LLM(Protocol):
    def chat_json(self, system: str, user: str, schema: dict) -> dict: ...
    def embed(self, texts: list[str], input_type: str) -> np.ndarray: ...
    def rerank(self, query: str, passages: list[str]) -> list[float]: ...


class _DiskCache:
    """Tiny key-value store in SQLite. Thread-safe enough for a demo app."""

    def __init__(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._db = sqlite3.connect(path, check_same_thread=False)
        self._db.execute("CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)")

    def get(self, key: str):
        with self._lock:
            row = self._db.execute("SELECT v FROM kv WHERE k=?", (key,)).fetchone()
        return json.loads(row[0]) if row else None

    def put(self, key: str, value) -> None:
        with self._lock:
            self._db.execute("INSERT OR REPLACE INTO kv VALUES (?,?)", (key, json.dumps(value)))
            self._db.commit()


class NvidiaClient:
    def __init__(self, api_key: str | None = None):
        from openai import OpenAI

        self.cfg = settings()["nvidia"]
        self.api_key = api_key or os.environ.get("NVIDIA_API_KEY")
        if not self.api_key:
            raise RuntimeError("NVIDIA_API_KEY is not set. Add it to .env or your Space/Actions secrets.")
        self.client = OpenAI(api_key=self.api_key, base_url=self.cfg["base_url"],
                             timeout=self.cfg["timeout_s"], max_retries=self.cfg["max_retries"])
        self.cache = _DiskCache(CACHE_DIR / "nvidia_cache.sqlite")

    # ---------- embeddings ----------
    def embed(self, texts: list[str], input_type: str) -> np.ndarray:
        """input_type is "query" for questions and "passage" for report text."""
        model, dims = self.cfg["embed_model"], self.cfg["embed_dimensions"]
        out: list[list[float] | None] = []
        missing: list[int] = []
        for i, t in enumerate(texts):
            hit = self.cache.get(f"emb|{model}|{dims}|{input_type}|{sha256(t)}")
            out.append(hit)
            if hit is None:
                missing.append(i)
        for start in range(0, len(missing), 32):     # small batches respect rate limits
            idx = missing[start:start + 32]
            resp = self.client.embeddings.create(
                model=model, input=[texts[i] for i in idx], encoding_format="float",
                dimensions=dims, extra_body={"input_type": input_type, "truncate": "END"},
            )
            for i, item in zip(idx, sorted(resp.data, key=lambda d: d.index)):
                out[i] = item.embedding
                self.cache.put(f"emb|{model}|{dims}|{input_type}|{sha256(texts[i])}", item.embedding)
        return np.asarray(out, dtype=np.float32)

    # ---------- reranking ----------
    def rerank(self, query: str, passages: list[str]) -> list[float]:
        model = self.cfg["rerank_model"]
        key = f"rr|{model}|{sha256(canonical_json([query, passages]))}"
        if (hit := self.cache.get(key)) is not None:
            return hit
        r = requests.post(
            self.cfg["rerank_url"],
            headers={"Authorization": f"Bearer {self.api_key}", "Accept": "application/json"},
            json={"model": model, "query": {"text": query},
                  "passages": [{"text": p} for p in passages], "truncate": "END"},
            timeout=self.cfg["timeout_s"],
        )
        r.raise_for_status()
        scores = [0.0] * len(passages)
        for item in r.json()["rankings"]:
            scores[item["index"]] = float(item["logit"])
        self.cache.put(key, scores)
        return scores

    # ---------- structured generation ----------
    def chat_json(self, system: str, user: str, schema: dict) -> dict:
        """Temperature 0 + fixed seed + guided_json: the model can only emit JSON matching schema."""
        last_err = None
        for attempt in range(self.cfg["max_retries"] + 1):
            try:
                resp = self.client.chat.completions.create(
                    model=self.cfg["chat_model"],
                    messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                    temperature=self.cfg["temperature"], top_p=self.cfg["top_p"],
                    seed=self.cfg["seed"], max_tokens=self.cfg["max_tokens"],
                    extra_body={"nvext": {"guided_json": schema}},
                )
                return json.loads(resp.choices[0].message.content)
            except (json.JSONDecodeError, TypeError) as e:   # bad JSON: try again, bounded
                last_err = e
                time.sleep(1 + attempt)
        raise RuntimeError(f"Model did not return valid JSON: {last_err}")
