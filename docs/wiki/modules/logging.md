````markdown
```mermaid
erDiagram
    LOG_ENTRY ||--|| CONTEXT
    CONTEXT {
        string request_id
        string log_level
        string timestamp
    }
```
````

# Module: Structured Logging (`src/<package>/logging.py`)

## Purpose

Configures structlog for production-grade JSON log lines and readable console output in development. Every log line carries a `request_id` via context variables, enabling end-to-end tracing without a distributed tracing system.

## Responsibilities

- **JSON logs in production**: `LOG_JSON=true` (default) → each log line is a JSON object on a single line.
- **Readable logs in dev**: `LOG_JSON=false` → structlog's `ConsoleRenderer` for pretty-printing.
- **Context variables**: `request_id` and other context are merged into every log line via `structlog.contextvars.merge_contextvars`.
- **Standard processors**: Log level, ISO-8601 timestamps (UTC), stack trace rendering, and exception formatting.

## Key Files

| File | Role |
|---|---|
| `src/logging.py` | `configure_logging(level, json)` and `get_logger(name)` |

## Public API (signatures, not bodies)

```python
from src.logging import configure_logging, get_logger

# Configure once at startup (from main.py lifespan)
configure_logging(level="INFO", json=True)  # JSON for prod; False for dev dev

# Get a logger for your module
log = get_logger(__name__)
log.info("Service started")
log.error("Something went wrong", exc_info=True)  # includes stack trace
```

## How It Works Inside

### `configure_logging(level: str = "INFO", json: bool = True) → None`

Builds a processor pipeline:

**Shared processors** (always included):
1. `structlog.contextvars.merge_contextvars` — adds `request_id` and any other context vars to the event dict
2. `structlog.processors.add_log_level` — adds the log level name (e.g. "info", "error")
3. `structlog.processors.TimeStamper(fmt="iso", utc=True)` — ISO-8601 timestamp in UTC
4. `structlog.processors.StackInfoRenderer()` — renders stack trace info (for exception logging)
5. `structlog.processors.format_exc_info` — formats exception info as a string

**Renderer** (chosen by `json` flag):
- If `json=True`: `structlog.processors.JSONRenderer()` — produces compact JSON output
- If `json=False`: `structlog.dev.ConsoleRenderer()` — human-readable key-value pairs

**Writer**: All output goes to `sys.stdout` via `structlog.PrintLoggerFactory(sys.stdout)`.

### `get_logger(name: str | None = None) → structlog.stdlib.BoundLogger`

Returns a bound logger instance. If `name` is provided (typically `__name__`), it's used as the logger name; otherwise the root logger is returned.

## Configuration via `config.py`

The `main.py` lifespan passes settings to `configure_logging()`:

```python
settings = get_settings()
configure_logging(settings.log_level, json=settings.log_json)
```

- `settings.log_level` → maps to the structlog filtering level (e.g. `logging.INFO`)
- `settings.log_json` → `True` for production (JSON lines), `False` for local development

## Dependencies

- **Uses**: `structlog` (the core library), `logging` (standard library for level lookup)
- **Used by**: `main.py` (at startup), every other module that calls `get_logger(__name__)`

## Gotchas

- **`LOG_JSON=false` is for local development only** — in production, always use `LOG_JSON=true` so log processing pipelines (ELK, Datadog, etc.) can parse the JSON.
- **`request_id` must be bound before logging** — the middleware in `main.py` binds it to contextvars; if you log outside of a request context, `request_id` won't appear unless you manually bind it.
- **Exception logging**: Use `log.error("message", exc_info=True)` to include the full stack trace. Without `exc_info`, exceptions are silently dropped after the first one per request.
- **Process-level caching**: `configure_logging()` configures the structlog framework globally. Calling it multiple times has no additional effect after the first call (the processor list is set once).
```