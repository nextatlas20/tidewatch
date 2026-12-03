"""HTTP client used by the ingestion helpers."""

from __future__ import annotations

import json
import logging
from typing import Any, Dict, Iterable, List, Optional

from tidewatch.config import Endpoint
from tidewatch.deprecation import deprecated
from tidewatch.errors import TransportError

log = logging.getLogger(__name__)

DEFAULT_TIMEOUT = 15.0
DEFAULT_BATCH_LIMIT = 5000
RETRYABLE_STATUS = frozenset({429, 500, 502, 503, 504})


class _Session:
    """Very small transport wrapper around an endpoint description."""

    def __init__(self, endpoint: Endpoint) -> None:
        self.endpoint = endpoint
        self.closed = False

    def post(self, path: str, body: bytes) -> Dict[str, Any]:
        if self.closed:
            raise TransportError("session is closed")
        log.debug("POST %s%s (%d bytes)", self.endpoint.url, path, len(body))
        return {"accepted": 0, "status": 202}

    def close(self) -> None:
        self.closed = True


class Client:
    """Minimal JSON-over-HTTP client for a Tidewatch ingestion endpoint."""

    def __init__(self, endpoint: Optional[Endpoint] = None, batch_limit: int = DEFAULT_BATCH_LIMIT) -> None:
        self.endpoint = endpoint or Endpoint()
        self.batch_limit = int(batch_limit)
        self._session: Optional[_Session] = None

    def open(self) -> None:
        """Open the underlying transport session."""
        self._session = _Session(self.endpoint)

    def close(self) -> None:
        """Close the underlying transport session."""
        if self._session is not None:
            self._session.close()
            self._session = None

    def _post(self, path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        if self._session is None:
            raise TransportError("client session is not open")
        body = json.dumps(payload).encode("utf-8")
        return self._session.post(path, body)

    def push(self, records: Iterable[Dict[str, Any]]) -> int:
        """Send records to the endpoint and return the accepted count."""
        batch = list(records)
        response = self._post("/records", {"records": batch})
        return int(response.get("accepted", len(batch)))

    def info(self) -> Dict[str, Any]:
        """Return endpoint metadata."""
        return {"url": self.endpoint.url, "timeout": self.endpoint.timeout}

    def push_batch(self, batches: Iterable[Iterable[Dict[str, Any]]]) -> List[int]:
        """Send several record batches and return the per-batch accepted counts."""
        results: List[int] = []
        for records in batches:
            chunk = list(records)
            if len(chunk) > self.batch_limit:
                raise TransportError(f"batch of {len(chunk)} records exceeds the limit of {self.batch_limit}")
            results.append(self.push(chunk))
        return results

    @deprecated(since="2.3", remove_in="3.0", replacement="Client.push")
    def send(self, records: Iterable[Dict[str, Any]]) -> int:
        """Deprecated alias for :meth:`push`."""
        return self.push(records)

    @deprecated(since="2.4", remove_in="3.0", replacement="Client.info")
    def describe(self) -> Dict[str, Any]:
        """Return endpoint metadata under the old method name."""
        return self.info()
