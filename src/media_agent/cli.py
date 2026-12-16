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
    b.add_argument("--no-embed", action="store_true", help="keyword index only (no API key needed)")
    a = sub.add_parser("ask")
    a.add_argument("question")
    a.add_argument("--user", default="story_writer", choices=["story_writer", "agency"])
    a.add_argument("--format", default="any")
    a.add_argument("--audience", default="")
    a.add_argument("--json", action="store_true")
    args = p.parse_args()

    from .nvidia import NvidiaClient
    if args.cmd == "build":
        from .index import build_snapshot
        llm = None if args.no_embed else NvidiaClient()
        print(json.dumps(build_snapshot(args.name, llm=llm), indent=1))
    else:
        from .graph import Agent, render_markdown
        from .index import Snapshot
        agent = Agent(llm=NvidiaClient(), snapshot=Snapshot(snapshot_dir()))
        ans = agent.ask(Brief(question=args.question, user_type=args.user, format=args.format, audience=args.audience))
        print(ans.model_dump_json(indent=1) if args.json else render_markdown(ans))


if __name__ == "__main__":
    main()
