"""Batch ingestion helpers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterator, List

from tidewatch.config import PipelineConfig


def read_records(path: str | Path) -> Iterator[Dict[str, Any]]:
    """Yield decoded records from a newline-delimited JSON file."""
    with Path(path).open("r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"record {number} is not valid JSON") from exc


def chunk(records: List[Dict[str, Any]], size: int) -> Iterator[List[Dict[str, Any]]]:
    """Split ``records`` into consecutive chunks of at most ``size`` items."""
    if size <= 0:
        raise ValueError("chunk size must be positive")
    for start in range(0, len(records), size):
        yield records[start : start + size]


def ingest_file(client, path: str | Path, config: PipelineConfig) -> int:
    """Read, chunk and push every record in ``path``."""
    accepted = 0
    for batch in chunk(list(read_records(path)), config.batch_size):
        accepted += client.push(batch)
    return accepted
