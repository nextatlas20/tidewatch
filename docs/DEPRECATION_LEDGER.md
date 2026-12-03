# Deprecation Ledger

Tidewatch retires public API on a fixed schedule. Every symbol that is still
importable but scheduled for removal is recorded in the table below; the code
marks it with `@deprecated(...)` from `tidewatch.deprecation`.

## 🕒 Sunset Ledger (3.0)

The rows are sorted by module path and then by line number. `Line` points at the
`@deprecated` decorator, `Replacement` is `-` when no alternative exists.

| Module | Symbol | Line | Since | Removal | Replacement |
| --- | --- | --- | --- | --- | --- |
| tidewatch/client.py | Client.send | 81 | 2.3 | 3.0 | Client.push |
| tidewatch/client.py | Client.describe | 86 | 2.4 | 3.0 | Client.info |
| tidewatch/sinks/buffer.py | BufferSink.write | 32 | 2.2 | 3.0 | BufferSink.append |
| tidewatch/sinks/buffer.py | BufferSink.drain_all | 44 | 2.7 | 3.0 | - |
| tidewatch/sinks/http.py | HttpSink | 13 | 2.0 | 3.0 | tidewatch.sinks.webhook.WebhookSink |
| tidewatch/transforms/window.py | rolling_window | 25 | 2.5 | 3.0 | sliding_window |
| tidewatch/utils/timeparse.py | parse_epoch | 32 | 2.7 | 3.0 | parse_timestamp |

### Retention policy

Symbols are removed no earlier than the release named in the Removal column.
Entries for a symbol are dropped from this ledger once the symbol is deleted
from the code base, and the ledger is refreshed at the start of every minor
release cycle.

### Review checklist

- Every row can be traced back to a `@deprecated` decorator in the tree.
- No symbol appears twice.
- The Removal column only lists the release covered by this ledger.
