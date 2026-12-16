"""Checks that the NVIDIA key works and which models it can use.

Runs in GitHub Actions with the NVIDIA_API_KEY secret. Each check runs on its
own, so one failure doesn't hide the others.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from media_agent.config import settings  # noqa: E402
from media_agent.nvidia import NvidiaClient  # noqa: E402

cfg = settings()["nvidia"]
c = NvidiaClient()
ids = sorted(m.id for m in c.client.models.list().data)
print(f"== {len(ids)} models visible to this key ==")
for i in ids:
    print("  ", i)

results = {}


def check(name, fn):
    try:
        out = fn()
        results[name] = True
        print(f"[OK]   {name}: {out}")
    except Exception as e:  # report and keep going
        results[name] = False
        print(f"[FAIL] {name}: {type(e).__name__}: {str(e)[:300]}")


def try_embed(model):
    r = c.client.embeddings.create(model=model, input=["हिंदी वेब सीरीज़ दर्शक", "Hindi web series audience"],
                                   encoding_format="float", extra_body={"input_type": "query", "truncate": "END"})
    a, b = r.data[0].embedding, r.data[1].embedding
    cos = sum(x * y for x, y in zip(a, b)) / ((sum(x * x for x in a) ** .5) * (sum(y * y for y in b) ** .5))
    return f"dim={len(a)} cosine(hindi, english)={cos:.3f}"


candidates = [cfg["embed_model"]] + [i for i in ids if "embed" in i and i != cfg["embed_model"]]
for m in candidates:
    check(f"embed {m}", lambda m=m: try_embed(m))

check(f"rerank {cfg['rerank_model']}",
      lambda: c.rerank("OTT audience size in India", ["India has many OTT users.", "Cricket scores."]))
check(f"chat_json {cfg['chat_model']}",
      lambda: c.chat_json("Reply in JSON.", "Say hello in Hindi.",
                          {"type": "object", "properties": {"hello": {"type": "string"}}, "required": ["hello"]}))

print("\nSummary:", {k: ("OK" if v else "FAIL") for k, v in results.items()})
sys.exit(0 if results.get(f"chat_json {cfg['chat_model']}") else 1)
