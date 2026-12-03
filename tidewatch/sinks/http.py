"""HTTP sink kept for pipelines configured before 2.0."""

from __future__ import annotations

import json
import urllib.request
from typing import Any, Dict, List

from tidewatch.deprecation import deprecated
from tidewatch.errors import TransportError


@deprecated(
    since="2.0",
    remove_in="3.0",
    replacement="tidewatch.sinks.webhook.WebhookSink",
)
class HttpSink:
    """POST every record to a fixed URL."""

    def __init__(self, url: str, timeout: float = 15.0) -> None:
        self.url = url
        self.timeout = float(timeout)

    def emit(self, records: List[Dict[str, Any]]) -> None:
        payload = json.dumps({"records": records}).encode("utf-8")
        request = urllib.request.Request(
            self.url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                response.read()
        except OSError as exc:
            raise TransportError(f"cannot reach {self.url}: {exc}") from exc
