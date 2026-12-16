"""Checks that the NVIDIA key works and that the models in settings.yaml exist.

Runs in GitHub Actions with the NVIDIA_API_KEY secret, so the key never
has to be pasted anywhere else.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from media_agent.config import settings  # noqa: E402
from media_agent.nvidia import NvidiaClient  # noqa: E402

cfg = settings()["nvidia"]
c = NvidiaClient()
ids = sorted(m.id for m in c.client.models.list().data)
print(f"{len(ids)} models visible to this key")
ok = True
for key in ("chat_model", "embed_model", "rerank_model"):
    present = cfg[key] in ids
    ok &= present or key == "rerank_model"    # rerankers are not always listed in /models
    print(f"  {key}: {cfg[key]} -> {'listed' if present else 'NOT LISTED'}")
if cfg["chat_model"] not in ids:
    print("Chat models that look like Nemotron:", [i for i in ids if "nemotron" in i][:20])

v = c.embed(["हिंदी वेब सीरीज़ दर्शक", "Hindi web series audience"], "query")
print("embedding shape:", v.shape, "cosine(hi,en)=", float(v[0] @ v[1] / ((v[0] @ v[0]) ** .5 * (v[1] @ v[1]) ** .5)))
print("rerank:", c.rerank("OTT audience size in India", ["India has many OTT users.", "Cricket scores."]))
out = c.chat_json("Reply in JSON.", "Say hello.", {"type": "object", "properties": {"hello": {"type": "string"}}, "required": ["hello"]})
print("chat_json:", out)
sys.exit(0 if ok else 1)
