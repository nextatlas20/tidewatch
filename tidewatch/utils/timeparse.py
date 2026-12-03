"""Timestamp parsing helpers."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

ISO_FORMATS = ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S")


def parse_timestamp(value: str, *, assume_utc: bool = True) -> datetime:
    """Parse an ISO-8601 or space separated timestamp."""
    text = value.strip()
    for fmt in ISO_FORMATS:
        try:
            parsed = datetime.strptime(text, fmt)
        except ValueError:
            continue
        if parsed.tzinfo is None and assume_utc:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed
    raise ValueError(f"unsupported timestamp: {value!r}")


def format_timestamp(moment: datetime) -> str:
    """Render ``moment`` in the canonical wire format."""
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
