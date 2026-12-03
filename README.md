# Tidewatch

Tidewatch is a small Python toolkit for moving sensor telemetry from edge
collectors into an ingestion service. It ships a JSON-over-HTTP client, a set of
sinks and a handful of stream transforms.

## Layout

```
tidewatch/
├── client.py            # HTTP client
├── config.py            # pipeline configuration objects
├── ingest.py            # newline-delimited JSON ingestion
├── cli.py               # command line entry point
├── sinks/               # buffer and HTTP sinks
├── transforms/          # window and resample helpers
└── utils/               # timestamp helpers
```

## Branches

* `main` — last shipped release (2.6.x)
* `staging` — work in progress for the 2.7 release

## Deprecations

Public API is retired on a fixed schedule. `docs/DEPRECATION_LEDGER.md` is the
source of truth for the next removal wave; retired symbols are marked in code
with `@deprecated(...)` from `tidewatch.deprecation`.

## Development

```bash
python -m pip install -e .
python -m tidewatch path/to/records.jsonl
```
