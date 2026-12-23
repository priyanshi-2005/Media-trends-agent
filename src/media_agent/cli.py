"""Command line entry points.

  python -m media_agent.cli build v1          # build snapshot v1 from approved reports
  python -m media_agent.cli ask "question"    # ask the agent
"""
from __future__ import annotations

import argparse
import json

from .config import snapshot_dir
from .schemas import Brief


def main() -> None:
    p = argparse.ArgumentParser(prog="media_agent")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("name")
    b.add_argument("--no-embed", action="store_true", help="keyword index only, without meaning search")
    a = sub.add_parser("ask")
    a.add_argument("question")
    a.add_argument("--user", default="story_writer", choices=["story_writer", "agency"])
    a.add_argument("--format", default="any")
    a.add_argument("--audience", default="")
    a.add_argument("--json", action="store_true")
    args = p.parse_args()

    if args.cmd == "build":      # needs no API key: the search model runs on this computer
        from .embedder import LocalEmbedder
        from .index import build_snapshot
        embedder = None if args.no_embed else LocalEmbedder()
        old = snapshot_dir(args.name) / "manifest.json"
        had = set(json.loads(old.read_text())["missing_sources"]) if old.exists() else None
        manifest = build_snapshot(args.name, embedder=embedder)
        print(json.dumps(manifest, indent=1))
        if embedder is not None and manifest["embeddings"] is None:
            raise SystemExit("ERROR: meaning search could not be added to the library, so it was not built correctly.")
        lost = sorted(set(manifest["missing_sources"]) - had) if had is not None else []
        if lost:   # e.g. a site blocked the download: never replace a good library with a smaller one
            raise SystemExit(f"ERROR: these reports were in the last library but could not be read now: {lost}")
    else:
        from .nvidia import NvidiaClient
        from .graph import Agent, render_markdown
        from .index import Snapshot
        agent = Agent(llm=NvidiaClient(), snapshot=Snapshot(snapshot_dir()))
        ans = agent.ask(Brief(question=args.question, user_type=args.user, format=args.format, audience=args.audience))
        print(ans.model_dump_json(indent=1) if args.json else render_markdown(ans))


if __name__ == "__main__":
    main()
