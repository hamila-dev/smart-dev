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

# Getting Started

## Prerequisites

| Tool | Version | Install |
|---|---|---|
| **uv** | latest | `curl -LsSf https://astral.sh/uv/install.sh \| sh` (Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 \| iex"`) |
| **Python** | 3.13 (or `python_version` from copier) | Included with `uv` |
| **Docker** | Desktop | [docker.com](https://www.docker.com/) (for Postgres, database features) |
| **Node.js 22+** | For frontend/MCP 21st.dev | [nodejs.org](https://nodejs.org/) or `nvm` |
| **Git** | already installed | `git --version` |

## 1. Install Tools Once

```bash
# Install uv (package manager + Python runner)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verify
uv --version
```

## 2. Start a New Project

```bash
# Copy the smart-dev template into my-app
uvx copier copy --trust gh:hamila-dev/smart-dev my-app

cd my-app
```

## 3. Answer the Setup Questions

Copier will ask several questions. Answer based on your needs:

| Question | Options | Recommended for typical app |
|---|---|---|
| **Project name** | e.g. `Kidolens` | Your project name |
| **New project?** | **yes** / no | **yes** for new projects |
| **Python / FastAPI backend?** | yes / no | **yes** |
| **PostgreSQL + Alembic?** | yes / no | **yes** if you store data |
| **React frontend?** | yes / no | no (unless you need a UI) |
| **Calls an LLM?** | yes / no | **yes** for AI apps |
| **MCP server?** | yes / no | no (unless you need MCP tools) |
| **Workflow** | Superpowers (default) / AI Blueprint / None | **Superpowers** |
| **Learning mode?** | yes / no | **yes** (recommended for learning) |
| **Python version** | e.g. `3.13` | **3.13** |
| **Coverage minimum** | e.g. `80` | **80** |

## 4. Post-Setup

```bash
# Copy .env.example to .env and fill in keys
cp .env.example .env
# Edit .env with your actual values:
#   DATABASE_URL, LLM_API_KEY, LLM_MODEL, LANGFUSE_*, GITHUB_PERSONAL_ACCESS_TOKEN, etc.

# Install dependencies and create virtual environment
uv sync

# Install git hooks (prek, gitleaks, zizmor, uv-lock)
uv run prek install

# Run the quality gates locally
uv run pytest                    # tests + coverage >= 80%
uv run ruff format --check .     # formatting check
uv run ruff check .              # lint + security
uv run ty check                  # type checking (warnings = errors)

# Start the development server
uv run uvicorn <package_name>.main:app --reload
# Example: uv run uvicorn kidolens.main:app --reload

# Open the auto-generated API docs
# Visit: http://localhost:8000/docs
```

## 5. Docker (optional, for production-like setup)

```bash
# Start Postgres Docker container
docker compose up db

# Or run manually:
docker run -d -p 5432:5432 --name db -e POSTGRES_DB=app -e POSTGRES_USER=app -e POSTGRES_PASSWORD=app postgres:16-alpine
```

## 6. MCP Servers (if mcp_server=true)

```bash
# The MCP server is auto-configured. Run it with:
uv run python -m <package>.mcp_server
# Example: uv run python -m kidolens.mcp_server
```

## 7. Next Steps

- **Describe the project to agents**: `AGENTS.md` is already populated with rules. Add `CLAUDE.md` if using Claude Code.
- **Learn the workflow**: Open your agent in the project folder. It reads `AGENTS.md` automatically.
- **Start building**: Use the `brainstorming` → `writing-plans` → `executing-plans` → `verification-before-completion` workflow.
- **Keep up to date**: When smart-dev improves, pull updates:
  ```bash
  uvx copier update --trust
  ```
  Then review `git diff` and commit your changes.

## 6. Directory Structure (after copy)

```
my-app/
├── AGENTS.md              rules for every agent
├── CLAUDE.md              "@AGENTS.md" so Claude Code reads the same rules
├── .agents/skills/         skills (open SKILL.md format)
├── .claude/skills/         one link per skill (Claude Code only)
├── .claude/settings.json  blocks reading .env and force-pushing
├── .mcp.json              MCP servers for each agent
├── pyproject.toml         deps + ruff + ty + pytest + coverage config
├── uv.lock                exact versions (commit it)
├── src/my_app/
│   ├── main.py            app, lifespan, request IDs, /health, /ready, /ask
│   ├── config.py          settings from env vars (pydantic-settings)
│   ├── logging.py         JSON logs (structlog)
│   ├── observability.py   OpenTelemetry (on when OTEL endpoint is set)
│   ├── db.py              async SQLAlchemy engine + session
│   └── mcp_server.py      MCP tools (if mcp_server=true)
├── tests/                 fast tests (no network, no LLM bill)
├── evals/                 LLM quality evals (DeepEval) + goldens.json
├── migrations/            database migrations (Alembic)
├── Dockerfile             multi-stage non-root image
├── compose.yaml           multi-container setup (db + app)
├── .pre-commit-config.yaml   hooks: ruff, uv-lock, gitleaks, zizmor
├── .github/workflows/     CI: gates + security + Trivy
├── .github/dependabot.yml  weekly grouped updates
└── docs/                  PROJECT.md, TOOLS.md, decisions/, wiki/, learning/
```

## 7. Learning Mode

If you enabled learning mode, your agent will:
- Mark concepts as **known** (just do it silently) or **learning** (one-line reminder, then you write the core part)
- At session end, propose profile updates (`new → learning → known`)
- Store lessons in `docs/learning/<concept>.md` and update `docs/learning/MAP.md`

Your profile lives at `~/.smart-dev/profile.md` and is shared across all your projects.
```