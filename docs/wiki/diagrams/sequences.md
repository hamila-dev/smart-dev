````markdown
```mermaid
sequenceDiagram
    participant User as User
    participant API as FastAPI App
    participant Svc as Services/Repositories
    participant DB as PostgreSQL
    participant LLM as LLM API
    participant Tracer as OpenTelemetry
    
    User->>API: HTTP request (X-Request-ID header)
    API->>API: Middleware adds request_id to structlog contextvars
    API->>Svc: Business logic (e.g. create_user, ask_question)
    
    alt database enabled
        Svc->>DB: SQLAlchemy async query (INSERT/SELECT)
        DB-->>Svc: Row data
    end
    
    alt llm_app enabled
        Svc->>LLM: POST /v1/chat/completions
        LLM-->>Svc: Model response
        Svc->>Tracer: LLM request/span
    end
    
    Svc-->>API: Return data (Pydantic model)
    API-->>User: JSON response + X-Request-ID header
```
````

## Key Workflows

### 1. User Request → Response (full path)

1. **User** sends HTTP request (optionally with `X-Request-ID` header)
2. **FastAPI middleware** (`main.py:47-56`) checks for existing `X-Request-ID`, otherwise generates a new UUIDv4 hex string, binds it to structlog contextvars, and propagates it to the response header
3. **`/health`** (liveness): immediate `200 {"status":"ok"}`, no dependency checks
4. **`/ready`** (readiness): checks each dependency (currently database reachability). Returns `200 {"status":"ok"}` or `503 {"status":"unavailable", "checks": {...}}`
5. **`/ask`** (LLM endpoint, `llm_app=true`):
   - Accepts `Question` Pydantic model (`question: str`, 1-2000 chars)
   - Calls `answer_question(body.question)` which is **synced on purpose** — FastAPI runs it in a thread pool, so the blocking LLM call is fine
   - Output goes through Pydantic validation (`Answer` model); `LLMOutputError` becomes `HTTPException(502)`
   - Every LLM call is traced by Langfuse when `LANGFUSE_*` keys are set
6. **Response** returned with `X-Request-ID` header matching the request

### 2. Database Migration Workflow

1. Developer runs: `uv run alembic revision --autogenerate -m "add notes table"`
2. Alembic generates a new migration file in `migrations/versions/`
3. Developer reviews the auto-generated SQL, adjusts if needed
4. Runs: `uv run alembic upgrade head` to apply to the database
5. CI runs `alembic upgrade head` as part of test setup

### 3. Git Hooks Workflow (prek)

1. On every `git commit`, `prek` runs fast hooks:
   - **ruff format** — checks/fixes formatting
   - **ruff check** — lint + bandit security (S rules)
   - **uv-lock** — verifies `uv.lock` matches `pyproject.toml`
   - **gitleaks** — scans for committed secrets
   - **zizmor** — checks GitHub Actions workflow security
2. If any hook fails, the commit is blocked
3. Developer fixes issues and recommits

### 4. CI/CD Workflow (GitHub Actions)

1. **`ci.yml`** runs on every push to main and on PRs:
   - `uv sync --locked` — ensures lockfile matches pyproject
   - `ruff format --check` — formatting check
   - `ruff check` — lint + security
   - `ty check` — type checking (warnings = errors)
   - `pytest` — tests + coverage gate (≥80%)
   - `prek run --all-files` — git hooks audit
   - `pip-audit` — known CVEs check
   - Docker build + Trivy image scan (if Docker available)
   - zizmor workflow security audit
2. **`security.yml`** runs weekly or on schedule:
   - gitleaks history scan (detects secrets committed in the past)
   - CodeQL analysis (Python, JS/TS, Actions)
   - Dependabot alerts for dependency vulnerabilities
3. All checks must pass before merge to main
```