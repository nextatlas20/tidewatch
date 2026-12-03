"""Timestamp parsing helpers."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from tidewatch.deprecation import deprecated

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


@deprecated(since="2.7", remove_in="3.0", replacement="parse_timestamp")
def parse_epoch(value: float, *, unit: str = "s") -> datetime:
    """Deprecated helper that accepted POSIX seconds or milliseconds."""
    scale = 1000.0 if unit == "ms" else 1.0
    return datetime.fromtimestamp(float(value) / scale, tz=timezone.utc)
