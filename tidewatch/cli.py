"""Command line entry points for ad-hoc ingestion runs."""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from tidewatch.client import Client
from tidewatch.config import load_config
from tidewatch.deprecation import deprecated
from tidewatch.ingest import ingest_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tidewatch")
    parser.add_argument("source", help="path to a newline-delimited JSON file")
    parser.add_argument("--config", default="pipeline.json")
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    config = load_config(args.config)
    if args.dry_run:
        print(f"would ingest {args.source} into {config.endpoint.url}")
        return 0
    client = Client(config.endpoint)
    client.open()
    try:
        accepted = ingest_file(client, args.source, config)
    finally:
        client.close()
    print(f"accepted {accepted} records")
    return 0


@deprecated(since="2.2", remove_in="2.8")
def main_legacy(argv: Optional[List[str]] = None) -> int:
    """Entry point kept for the 2.x shell wrapper."""
    print("tidewatch 2.x compatibility entry point", file=sys.stderr)
    return main(argv)
