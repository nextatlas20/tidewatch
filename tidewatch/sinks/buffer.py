"""In-memory buffering sink."""

from __future__ import annotations

import threading
from typing import Any, Dict, List

from tidewatch.deprecation import deprecated

MAX_BUFFER_LIMIT = 100000
DEFAULT_LIMIT = 1000


class BufferSink:
    """Collect records in memory and hand them downstream in batches."""

    def __init__(self, limit: int = DEFAULT_LIMIT) -> None:
        if limit <= 0 or limit > MAX_BUFFER_LIMIT:
            raise ValueError(f"limit must be between 1 and {MAX_BUFFER_LIMIT}")
        self.limit = int(limit)
        self._items: List[Dict[str, Any]] = []
        self._lock = threading.Lock()

    def append(self, record: Dict[str, Any]) -> None:
        """Add one record, flushing when the buffer is full."""
        with self._lock:
            self._items.append(record)
            full = len(self._items) >= self.limit
        if full:
            self.flush()

    @deprecated(since="2.2", remove_in="3.0", replacement="BufferSink.append")
    def write(self, record: Dict[str, Any]) -> None:
        """Deprecated alias for :meth:`append`."""
        self.append(record)

    def flush(self) -> List[Dict[str, Any]]:
        """Drain the buffer and return everything it held."""
        with self._lock:
            batch = self._items
            self._items = []
        return batch

    @deprecated(since="2.7", remove_in="3.0")
    def drain_all(self) -> List[Dict[str, Any]]:
        """Deprecated blocking drain used by the old scheduler."""
        return self.flush()


def merge(sinks: List[BufferSink]) -> List[Dict[str, Any]]:
    """Flush several sinks and concatenate their contents."""
    records: List[Dict[str, Any]] = []
    for sink in sinks:
        records.extend(sink.flush())
    return records
