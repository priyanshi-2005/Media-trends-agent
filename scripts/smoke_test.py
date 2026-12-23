"""Checks that the NVIDIA key works and which models it can use.

Runs in GitHub Actions with the NVIDIA_API_KEY secret. Each check runs on its
own, so one failure doesn't hide the others.
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from media_agent.config import settings  # noqa: E402
from media_agent.nvidia import NvidiaClient  # noqa: E402
from media_agent.retrieve import describe_error  # noqa: E402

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
        print(f"[FAIL] {name}: {describe_error(e)[:400]}")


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
SCHEMA = {"type": "object", "properties": {"hello_hindi": {"type": "string"}, "count": {"type": "integer"}},
          "required": ["hello_hindi", "count"]}
PROMPT = "Say hello in Hindi (Devanagari) and count the words in: 'Hindi web series audience'."


def try_chat(model, mode):
    t = time.time()
    a = c.chat_json("Reply only in JSON.", PROMPT, SCHEMA, model=model, mode=mode)
    b = c.chat_json("Reply only in JSON.", PROMPT, SCHEMA, model=model, mode=mode)
    return f"{time.time() - t:.1f}s for 2 calls, same_both_times={a == b}, reply={a}"


chat_models = [cfg["chat_model"]] + [m for m in (
    "nvidia/nemotron-3-ultra-550b-a55b", "nvidia/nemotron-3.5-lightning-30b-a3b",
    "qwen/qwen4-35b-a3b", "z-ai/glm-5.3-flash", "moonshotai/kimi-k3.1-pro") if m in ids and m != cfg["chat_model"]]
for m in chat_models:
    for mode in ("json_schema", "guided_json", "json_object"):
        check(f"chat {m} [{mode}]", lambda m=m, mode=mode: try_chat(m, mode))

print("\nSummary:")
for k, v in results.items():
    print(f"  {'OK  ' if v else 'FAIL'} {k}")
main_ok = results.get(f"chat {cfg['chat_model']} [{cfg.get('structured_output', 'json_schema')}]")
sys.exit(0 if main_ok and results.get(f"embed {cfg['embed_model']}") else 1)
