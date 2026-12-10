# Changelog

## v2.0.0 (2026-12-10)

smart-dev is now a **Copier template** with a production layer and a learning mode.

- **Breaking:** `scripts/install.sh` and the "Use this template" flow are replaced
  by `uvx copier copy --trust gh:hamila-dev/smart-dev <dir>`. Projects can now
  pull later improvements with `uvx copier update --trust`.
- Production layer for Python/FastAPI: uv, ruff (with security rules), ty,
  pytest + coverage gate, prek hooks (ruff, uv-lock, gitleaks, zizmor),
  CI (gates, pip-audit, Docker build + Trivy), security workflow (gitleaks,
  CodeQL), Dependabot, SHA-pinned actions, hardened multi-stage Dockerfile,
  `/health` + `/ready`, structlog, OpenTelemetry, pydantic-settings, Alembic.
- Optional LLM layer: Langfuse v5 tracing, validated outputs, DeepEval evals
  workflow. Optional MCP server on the MCP Python SDK v2.
- Learning mode: `adaptive-teaching` skill + a learner profile shared by all
  projects (`~/.smart-dev/profile.md`): known → silent, new → understand then apply.
- Workflow choice: Superpowers (default), AI Blueprint, or none.
- `.claude/skills` now holds one link per skill (Claude Code's recommended layout;
  AI Blueprint refuses a symlinked folder). `scripts/link-skills.py` rebuilds them.
- `.claude/settings.json` denies reading `.env`/keys and force-pushing.
- Gemini CLI config uses `context.fileName`. Langfuse env var is `LANGFUSE_BASE_URL`.
- Removed the non-standard `tools:` field from the eval-harness skill (breaks non-Claude agents).

## v1 (2026-12)

Skills, AGENTS.md and MCP configs for every agent, installed with `install.sh`.
