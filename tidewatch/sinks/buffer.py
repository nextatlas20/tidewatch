"""In-memory buffering sink."""

from __future__ import annotations

import threading
from typing import Any, Dict, List

from tidewatch.deprecation import deprecated


class BufferSink:
    """Collect records in memory and hand them downstream in batches."""

    def __init__(self, limit: int = 1000) -> None:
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


def merge(sinks: List[BufferSink]) -> List[Dict[str, Any]]:
    """Flush several sinks and concatenate their contents."""
    records: List[Dict[str, Any]] = []
    for sink in sinks:
        records.extend(sink.flush())
    return records
