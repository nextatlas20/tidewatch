"""Configuration objects for the ingestion pipeline."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from tidewatch.deprecation import deprecated
from tidewatch.errors import ConfigError

DEFAULT_ENDPOINT = "https://ingest.tidewatch.local/v1"
DEFAULT_BATCH_SIZE = 250


@dataclass
class Endpoint:
    """A single ingestion endpoint."""

    url: str = DEFAULT_ENDPOINT
    timeout: float = 15.0
    headers: Dict[str, str] = field(default_factory=dict)


@dataclass
class PipelineConfig:
    """Decoded representation of a pipeline configuration file."""

    endpoint: Endpoint = field(default_factory=Endpoint)
    batch_size: int = DEFAULT_BATCH_SIZE
    sinks: List[str] = field(default_factory=list)
    labels: Dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, payload: Dict[str, Any]) -> "PipelineConfig":
        endpoint_payload = payload.get("endpoint", {})
        endpoint = Endpoint(
            url=endpoint_payload.get("url", DEFAULT_ENDPOINT),
            timeout=float(endpoint_payload.get("timeout", 15.0)),
            headers=dict(endpoint_payload.get("headers", {})),
        )
        return cls(
            endpoint=endpoint,
            batch_size=int(payload.get("batch_size", DEFAULT_BATCH_SIZE)),
            sinks=list(payload.get("sinks", [])),
            labels=dict(payload.get("labels", {})),
        )


def load_config(path: str | os.PathLike[str]) -> PipelineConfig:
    """Read a JSON pipeline configuration from ``path``."""
    document = Path(path)
    try:
        payload = json.loads(document.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigError(f"cannot read configuration {document}: {exc}") from exc
    return PipelineConfig.from_dict(payload)


@deprecated(since="2.1", remove_in="3.0", replacement="load_config")
def load_legacy_config(path: str, *, section: Optional[str] = None) -> Dict[str, Any]:
    """Read the pre-2.0 INI-style configuration format."""
    document = Path(path)
    try:
        payload = json.loads(document.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigError(f"cannot read configuration {document}: {exc}") from exc
    if section is not None:
        return dict(payload.get(section, {}))
    return dict(payload)
