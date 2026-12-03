"""Resampling helpers for time series recordings."""

from __future__ import annotations

from typing import Any, Dict, Iterator, List

from tidewatch.deprecation import deprecated
from tidewatch.utils.timeparse import parse_timestamp

UNIT_SECONDS = {"s": 1.0, "m": 60.0, "h": 3600.0}


def _interval_to_seconds(interval: str) -> float:
    text = interval.strip().lower()
    if not text:
        raise ValueError("interval must not be empty")
    unit = text[-1]
    if unit in UNIT_SECONDS:
        return float(text[:-1]) * UNIT_SECONDS[unit]
    return float(text)


def resample(
    records: List[Dict[str, Any]],
    interval_seconds: float,
) -> Iterator[List[Dict[str, Any]]]:
    """Group records into buckets of ``interval_seconds``."""
    if interval_seconds <= 0:
        raise ValueError("interval must be positive")
    buckets: Dict[int, List[Dict[str, Any]]] = {}
    for record in records:
        moment = parse_timestamp(record["timestamp"])
        key = int(moment.timestamp() // interval_seconds)
        buckets.setdefault(key, []).append(record)
    for key in sorted(buckets):
        yield buckets[key]


@deprecated(since="2.4", remove_in="3.1", replacement="resample")
def resample_legacy(records: List[Dict[str, Any]], interval: str) -> Iterator[List[Dict[str, Any]]]:
    """Deprecated method that accepts a human readable interval."""
    return resample(records, _interval_to_seconds(interval))
