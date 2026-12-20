````markdown
```mermaid
erDiagram
    USER ||--o{ CARD : owns
    CARD {
        uuid id PK
        string email
        string nfc_uid
    }
```
````

# Module: Main FastAPI Application (`src/<package>/main.py`)

## Purpose

The FastAPI application entry point. Handles lifespan startup/shutdown, request ID middleware, health/readiness checks, and the LLM query endpoint. Wires together all other modules (config, logging, observability, database, LLM, MCP server).

## Responsibilities

- **Lifespan**: On startup, reads settings, configures logging, sets up tracing. On shutdown, flushes Langfuse traces and disposes the DB engine.
- **Request ID middleware**: Every request gets a `X-Request-ID` header (or reuses one sent by the client). The ID is also bound to structlog contextvars so it appears on every log line.
- **`/health`** (liveness): Returns `{"status":"ok"}` immediately — never checks dependencies. Used by container orchestration (K8s liveness probe).
- **`/ready`** (readiness): Checks each dependency (currently database reachability). Returns `200 {"status":"ok"}` or `503 {"status":"unavailable", "checks": {...}}`. Used by K8s readiness probe.
- **`/ask`** (LLM endpoint, only when `llm_app=true`): Accepts a `Question` Pydantic model, calls the LLM, validates output with Pydantic, returns an `Answer` model. Errors become `502 Bad Gateway`.

## Key Files

| File | Role |
|---|---|
| `src/main.py` | FastAPI app, lifespan, middleware, routes |
| `src/config.py` | Settings via `get_settings()` (called from main.py) |
| `src/logging.py` | Structured logger configuration |
| `src/observability.py` | OpenTelemetry setup |
| `src/db.py` (when database) | Database health check and engine disposal |
| `src/llm.py` (when llm_app) | Traced LLM call with Pydantic validation |
| `src/mcp_server.py` (when mcp_server) | MCP server implementation |

## Public API (signatures, not bodies)

```python
# From main.py
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:  # startup/shutdown

async def request_id(request: Request, call_next) -> Response:  # middleware

@app.get("/health", tags=["ops"]) -> dict[str, str]:  # liveness

@app.get("/ready", tags=["ops"]) -> JSONResponse:  # readiness

@app.post("/ask", tags=["llm"]) -> Answer:  # LLM query (when llm_app)
```

## How It Works Inside

1. **Import**: `main.py` imports `get_settings`, `configure_logging`, `setup_tracing`, and conditionally `check_database`/`dispose_engine`/`answer_question`.
2. **Lifespan**: On enter, calls `get_settings()`, `configure_logging()`, `setup_tracing(app, settings.app_name)`. On exit, calls `shutdown_tracing()` and `await dispose_engine()`.
3. **Middleware**: Extracts `X-Request-ID` header or generates `uuid.uuid4().hex`, binds it via `structlog.contextvars.bind_contextvars()`, then calls `call_next()`. After the response, sets the header `response.headers["x-request-id"] = rid`.
4. **Routes**: `/health` is a simple liveness check. `/ready` conditionally checks the database. `/ask` (when enabled) validates input, calls LLM, and handles `LLMOutputError` → 502.

## Dependencies

- **Uses**: `config.py` (settings), `logging.py` (logger), `observability.py` (tracing), `db.py` (DB health), `llm.py` (LLM, when enabled), `mcp_server.py` (MCP, when enabled)
- **Used by**: Git hooks (`prek`), CI (`ci.yml`), developers running locally

## Gotchas

- The `/ask` endpoint is **synced on purpose** — FastAPI runs it in a thread pool, so the blocking LLM call doesn't block the event loop. Don't try to make it `async def` unless you also make the LLM call async.
- `get_settings()` uses `lru_cache` — it's only instantiated once per process. Changes to `.env` require a process restart.
- Tracing is **off by default** — `setup_tracing()` returns `False` if `OTEL_EXPORTER_OTLP_ENDPOINT` is not set. No runtime overhead unless you opt in.
- The `/ready` check only validates the database (when `database=true`). Add other dependency checks if needed.
```