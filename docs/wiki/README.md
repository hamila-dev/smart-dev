````markdown
```mermaid
erDiagram
    USER ||--o{ PROJECT : uses
    PROJECT {
        string name
        bool backend
        bool database
        bool llm_app
    }
```
````

# smart-dev Wiki

This project (the `smart-dev` template) provides a production-ready setup for every project and every AI coding agent (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode).

## What This Project Is

A Copier-based template that generates a standardized project structure with:

- **Python/FastAPI backend** with structured logging, OpenTelemetry tracing, and health checks
- **PostgreSQL database** with Alembic migrations and async SQLAlchemy
- **LLM integration** with Langfuse tracing, output validation via Pydantic, and DeepEval evals
- **MCP servers** for GitHub, Postgres, Context7, 21st.dev, Playwright, Graphify, and Strix
- **Quality gates**: ruff lint/formatter, ty type checker, pytest with coverage, prek git hooks
- **Security**: gitleaks, CodeQL, Trivy image scan, zizmor workflow lint
- **Docker** multi-stage non-root image with health checks and ready checks
- **CI/CD** GitHub Actions with pip-audit, dependency updates, and security scanning

## Key Concepts

| Concept | Description |
|---|---|
| `AGENTS.md` | Rules every agent must follow in this project |
| `pyproject.toml` | Dependencies, lint, type check, and test configuration |
| `config.py` | Pydantic-settings read from environment variables |
| `logging.py` | Structured JSON logs (production) or readable dev logs |
| `observability.py` | OpenTelemetry tracing (off unless OTEL endpoint is set) |
| `main.py` | FastAPI app with lifespan, /health, /ready, /ask endpoints |
| `prek` | Fast pre-commit hooks: ruff, uv-lock, gitleaks, zizmor |
| `Dockerfile` | Multi-stage build, non-root user, slim runtime |

## Entry Points

- `src/<package>/main.py` - FastAPI application entry point
- `src/config.py` - Settings configuration
- `uv run pytest` - Run all tests + coverage gate
- `uv run prek run --all-files` - Run git hooks (secrets, lockfile, workflows)
- `uvx copier update --trust` - Pull smart-dev improvements

## Module Map

[[modules/main.md]] | Main FastAPI application
[[modules/config.md]] | Pydantic settings and environment configuration
[[modules/logging.md]] | Structured logging setup
[[modules/observability.md]] | OpenTelemetry tracing
[[modules/database.md]] | Database layer with SQLAlchemy + Alembic (if enabled)
[[modules/llm.md]] | LLM integration (when llm_app=true)
[[modules/mcp_server.md]] | MCP server (when mcp_server=true)
[[modules/tests.md]] | Test suite and quality gates

## Getting Started

See [[getting-started.md]] for installation and running the project.

## Concept Map

[[concept-map.md]]

## Architecture Diagram

[[architecture.md]]

## C4 Architecture Diagram

[[diagrams/c4.md]]

## Key Workflow Diagrams

[[diagrams/sequences.md]]

## Database Schema (ER Diagram)

[[diagrams/database.md]] (if database enabled)

## Core Type Definitions

[[diagrams/class-diagram.md]]
```