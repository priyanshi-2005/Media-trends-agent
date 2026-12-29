"""Loads config/settings.yaml once. All tunable numbers live there, not in code."""
from __future__ import annotations

import hashlib
import json
import os
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT / "config" / "settings.yaml"
DATA_DIR = ROOT / "data"
SNAPSHOTS_DIR = DATA_DIR / "snapshots"
CACHE_DIR = Path(os.environ.get("MEDIA_AGENT_CACHE", ROOT / ".cache"))


@lru_cache(maxsize=1)
def settings() -> dict:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


@lru_cache(maxsize=1)
def word_list() -> list[dict]:
    """Everyday phrases and the words that reports use for them (config/word_list.yaml)."""
    with open(ROOT / "config" / "word_list.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


@lru_cache(maxsize=1)
def corrections() -> list[dict]:
    """Report text that came out wrong when the file was read (config/corrections.yaml)."""
    with open(ROOT / "config" / "corrections.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def canonical_json(obj) -> str:
    """Same data -> same string, always (sorted keys, no whitespace)."""
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def snapshot_dir(name: str | None = None) -> Path:
    return SNAPSHOTS_DIR / (name or settings()["snapshot"])
