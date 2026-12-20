````markdown
```mermaid
mindmap
  root((smart-dev Template))
    Project Setup
      Copier template (gh:hamila-dev/smart-dev)
      AGENTS.md rules
      Quality gates (ruff, ty, pytest, prek)
    Backend
      FastAPI app (main.py)
      Pydantic settings (config.py)
      Structured logging (logging.py)
      OpenTelemetry (observability.py)
      Database layer (db.py + Alembic)
    LLM Integration
      Langfuse tracing
      Output validation (Pydantic models)
      DeepEval evals
    MCP Servers
      GitHub MCP
      Postgres MCP (read-only)
      Context7 MCP
      21st.dev MCP
      Playwright MCP
      Graphify CLI
      Strix security
    Build & Deploy
      Dockerfile (multi-stage, non-root)
      docker-compose.yml
      GitHub Actions CI
      Git hooks (prek)
    Configuration
      Environment variables (.env)
      .env.example template
      Copier answers (.copier-answers.yml)
```
````

## How the Pieces Relate

- **`AGENTS.md`** imports the rules from the root, so every agent working in this project follows the same workflow, skills, and quality gates.
- **`config.py`** reads all settings from environment variables (`.env`), never hard-codes values, and uses `pydantic-settings` with `lru_cache` for the `get_settings()` singleton.
- **`logging.py`** configures structlog for JSON lines in production (`LOG_JSON=true`) or readable console output in dev (`LOG_JSON=false`), and every log line carries a `request_id` via context variables.
- **`observability.py`** enables OpenTelemetry tracing only when `OTEL_EXPORTER_OTLP_ENDPOINT` is set; otherwise it's a no-op.
- **`main.py`** wires everything together: lifespan startup/shutdown, request-ID middleware, `/health` (liveness), `/ready` (readiness with dependency checks), and `/ask` (LLM query when `llm_app=true`).
- **`prek`** runs on every `git commit`: ruff format/check, uv-lock guard, gitleaks secret scan, and zizmor workflow security audit.
- **CI** (`.github/workflows/ci.yml`) runs the same quality gates plus `pip-audit` (known CVEs), Docker build with Trivy image scan, and zizmor lint.
- **Database** migrations live in `migrations/` (Alembic), managed via `db.py` (async SQLAlchemy engine + session). Schema changes go through `alembic revision --autogenerate` and `alembic upgrade head` — never edit by hand.
- **LLM calls** are untrusted: output is parsed by a Pydantic model (`llm.py`), so bad output returns a clean 502, not a crash or injection.
- **Docker** uses a multi-stage build: `uv` installs deps into a slim image, runs as non-root, with `/health` (alive) and `/ready` (dependencies OK → else 503) checks.