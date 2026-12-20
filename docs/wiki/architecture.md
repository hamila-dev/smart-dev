## Architecture Overview

**Data flow**: HTTP request → FastAPI middleware (request ID) → endpoint handler → services/repositories → PostgreSQL → response → JSON logger → OpenTelemetry trace.

**State lifecycle**: Request-scoped (request ID in structlog contextvars), app-scoped (settings singleton via `lru_cache`), session-scoped (DB connection pool), app shutdown (tracing flush, DB engine dispose).

### Components

| Component | File | Responsibility |
|---|---|---|
| **FastAPI app** | `src/<package>/main.py` | Lifespan, health/ready checks, middleware, routing |
| **Settings** | `src/<package>/config.py` | Environment variables → Pydantic Settings |
| **Logger** | `src/<package>/logging.py` | Structured JSON/Console output |
| **Tracing** | `src/<package>/observability.py` | OpenTelemetry (off unless OTEL endpoint set) |
| **Database** | `src/<package>/db.py` | Async SQLAlchemy engine + session factory |
| **LLM** | `src/<package>/llm.py` (when llm_app) | Traced LLM call, Pydantic output validation |
| **MCP server** | `src/<package>/mcp_server.py` (when mcp_server) | MCP Python SDK v2 tools |

### Data Flow (numbered steps)

1. **Request enters** FastAPI → middleware adds `request_id` to structlog contextvars.
2. **`/health`** responds `{"status":"ok"}` immediately — never checks dependencies.
3. **`/ready`** checks each dependency (DB reachable, LLM reachable) and returns `200` or `503`.
4. **Endpoint handler** runs business logic, calling services/repositories.
5. **LLM call** (if `llm_app`) goes through `llm.py`: traced, validated by Pydantic, errors become 502.
6. **Repository** reads/writes via async SQLAlchemy session.
7. **Response** returned → middleware adds `request_id` header → structlog logger emits JSON line.

### Key Design Decisions

- **Request ID** on every log line and response header — enables end-to-end tracing without distributed systems.
- **`/ready`** as the single gate for "can serve traffic?" — CI and Kubernetes use this for liveness/readiness probes.
- **LLM output validated by Pydantic** — never trust model output directly; bad output returns 502, not crash/injection.
- **Tracing off by default** — `OTEL_EXPORTER_OTLP_ENDPOINT` must be set to enable; keeps dev environment fast and cheap.
- **`prek` hooks on every commit** — catches secrets, lockfile drift, and workflow security before the commit even lands.
- **Non-root Docker image** — `uv` build stage installs deps, then copies only the app + runtime deps into a slim image running as `app` user.