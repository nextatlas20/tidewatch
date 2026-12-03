"""Tidewatch telemetry ingestion toolkit."""

__version__ = "2.7.0"

from tidewatch.client import Client
from tidewatch.config import PipelineConfig, load_config

__all__ = ["Client", "PipelineConfig", "load_config"]
