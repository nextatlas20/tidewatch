"""Window based transforms."""

from __future__ import annotations

from typing import Any, Dict, Iterable, Iterator, List

from tidewatch.deprecation import deprecated


def sliding_window(
    records: Iterable[Dict[str, Any]],
    size: int,
    step: int = 1,
) -> Iterator[List[Dict[str, Any]]]:
    """Yield overlapping windows of ``size`` records."""
    buffer: List[Dict[str, Any]] = list(records)
    if size <= 0:
        raise ValueError("size must be positive")
    if step <= 0:
        raise ValueError("step must be positive")
    for start in range(0, max(len(buffer) - size + 1, 0), step):
        yield buffer[start : start + size]


@deprecated(since="2.5", remove_in="3.0", replacement="sliding_window")
def rolling_window(records: Iterable[Dict[str, Any]], size: int) -> Iterator[List[Dict[str, Any]]]:
    """Deprecated fixed-step window helper."""
    return sliding_window(records, size, step=size)
