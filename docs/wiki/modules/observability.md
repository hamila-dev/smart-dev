````markdown
```mermaid
erDiagram
    TRACE ||--|| SPAN
    SPAN {
        string trace_id
        string span_name
        string context
    }
```
````

# Module: OpenTelemetry Tracing (`src/<package>/observability.py`)

## Purpose

OpenTelemetry tracing for the FastAPI application. Tracing is **off by default** and only enabled when the `OTEL_EXPORTER_OTLP_ENDPOINT` environment variable is set. This keeps the development environment fast and cheap while allowing production observability when needed.

## Responsibilities

- **Feature flag**: Reads `OTEL_EXPORTER_OTLP_ENDPOINT` — if set, initializes the full OpenTelemetry stack; if not, returns `False` and tracing is a no-op.
- **Service name**: Uses the `app_name` from Pydantic settings as the service name in the resource metadata.
- **Automatic instrumentation**: Instruments the FastAPI app (excluding `/health` and `/ready` endpoints).
- **OTLP exporter**: Sends spans to the configured OTLP endpoint (typically Langfuse or any compatible backend).
- **Batch processing**: Uses `BatchSpanProcessor` for efficiency (spans are flushed in batches rather than individually).

## Key Files

| File | Role |
|---|---|
| `src/observability.py` | `setup_tracing(app, service_name)` — enable/disable and configure tracing |

## Public API (signatures, not bodies)

```python
from src.observability import setup_tracing

# Enable tracing (returns True if enabled, False if disabled)
enabled = setup_tracing(app, "my-service")

# Returns:
# - True: tracing was initialized and OTLP endpoint was set
# - False: tracing was skipped (no OTEL_EXPORTER_OTLP_ENDPOINT)
```
````

## How It Works Inside

### `setup_tracing(app: FastAPI, service_name: str) → bool`

1. **Check endpoint**: Reads `os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT")`. If the environment variable is not set or is empty, immediately returns `False`. Tracing remains a no-op for the entire process.

2. **If endpoint is set**:
   - Creates a `TracerProvider` with a `Resource` containing `{"service.name": service_name}`
   - Adds a `BatchSpanProcessor` with an `OTLPSpanExporter` pointing to the endpoint URL
   - Sets the global tracer provider via `trace.set_tracer_provider(provider)`
   - Instruments the FastAPI app using `FastAPIInstrumentor.instrument_app(app, excluded_urls="health,ready")`
   - Returns `True`

3. **Lifespan integration**: In `main.py`, the lifespan calls `setup_tracing(app, settings.app_name)` and stores the result. On shutdown, if tracing was enabled, `shutdown_tracing()` is called to flush any buffered spans before the process exits.

### Langfuse Integration

When `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, and `LANGFUSE_BASE_URL` are set (in `.env`), the OTLP endpoint typically points to `https://cloud.langfuse.com/api/public/otlp`. Langfuse uses the OpenTelemetry protocol to receive traces, prompt tokens, costs, and latency data.

### Shutdown Flow

In `main.py` lifespan:
```python
yield  # app runs
# After yield:
{%- if llm_app %}
    shutdown_tracing()  # send buffered Langfuse traces before exit
{%- endif %}
```

This ensures that the last few spans (especially LLM calls) are flushed to the OTLP endpoint before the process terminates.

## Dependencies

- **Uses**: `opentelemetry`, `opentelemetry-exporter-otlp-proto-http`, `opentelemetry-sdk`, `opentelemetry-instrumentation-fastapi`
- **Used by**: `main.py` (lifespan), Langfuse for LLM trace visibility

## Gotchas

- **Tracing is opt-in**: Set `OTEL_EXPORTER_OTLP_ENDPOINT` in `.env` to enable. Default is "off" — no performance overhead in dev.
- **`excluded_urls="health,ready"`**: The health and readiness endpoints are NOT instrumented — they're too fast and too critical to have tracing overhead or potential failure modes.
- **Endpoint must be reachable**: If `OTEL_EXPORTER_OTLP_ENDPOINT` is set but the endpoint is down, the app will still start but spans may fail to export. Consider adding retry/timeout logic at the exporter level if needed.
- **Service name matters**: The `service_name` parameter appears in the OpenTelemetry resource. Use the project name or a descriptive identifier so traces are easily discoverable in the observability backend.
- **Shutdown flush**: Always pair `setup_tracing()` with a flush on shutdown. Without it, the last batch of spans is lost.
```