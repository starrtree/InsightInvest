from __future__ import annotations

import argparse

from .db import init_db
from .pipeline import process_pending_episodes, sync_episodes


def main() -> None:
    parser = argparse.ArgumentParser(description="InsightInvest ingestion CLI")
    parser.add_argument("command", choices=["init", "sync", "process", "run"])
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()

    if args.command == "init":
        init_db()
        print("Database initialized")
    elif args.command == "sync":
        init_db()
        print(f"Episodes added: {sync_episodes()}")
    elif args.command == "process":
        init_db()
        print(f"Episodes processed: {process_pending_episodes(limit=args.limit)}")
    else:
        init_db()
        added = sync_episodes()
        done = process_pending_episodes(limit=args.limit)
        print(f"Run complete. Added={added}, Processed={done}")


if __name__ == "__main__":
    main()
