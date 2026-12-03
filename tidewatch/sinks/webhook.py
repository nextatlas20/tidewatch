"""Webhook sink that replaced the pre-2.0 HTTP sink."""

from __future__ import annotations

import json
import urllib.request
from typing import Any, Dict, List

from tidewatch.errors import TransportError


class WebhookSink:
    """POST batches of records to a webhook endpoint."""

    def __init__(self, url: str, timeout: float = 10.0, token: str | None = None) -> None:
        self.url = url
        self.timeout = float(timeout)
        self.token = token

    def emit(self, records: List[Dict[str, Any]]) -> None:
        payload = json.dumps({"records": records}).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        request = urllib.request.Request(self.url, data=payload, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                response.read()
        except OSError as exc:
            raise TransportError(f"cannot reach webhook {self.url}: {exc}") from exc
