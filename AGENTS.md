# AGENTS.md

Rules for every AI coding agent working in this project (Claude Code, Codex,
Cursor, Gemini CLI, GitHub Copilot, OpenCode, and others).

## 1. Workflow: plan → build → prove, one feature at a time

Follow these skills in order. Each lives in `.agents/skills/<name>/SKILL.md`;
**read the SKILL.md before you start that step.**

1. **brainstorming**: before any new feature, clarify what we're building and
   agree on a design. No code until the design is approved.
2. **writing-plans**: turn the design into small, testable tasks.
3. **executing-plans** (or **subagent-driven-development** if your agent can
   start sub-agents): do the tasks one by one.
4. **test-driven-development**: write a failing test first, then the code.
5. **systematic-debugging**: for any bug, find the root cause before fixing.
6. **verification-before-completion**: never say "done" without running the
   tests or commands that prove it.
7. **requesting-code-review** / **receiving-code-review**: review before merge.
8. **finishing-a-development-branch**: merge or open a PR cleanly.

Record important decisions in `docs/decisions/` (one short Markdown file each:
context, decision, consequences).

## 2. Skills by task

| When you are... | Read this skill |
|---|---|
| Explaining code, documenting, drawing architecture / DB schema | `code-wiki` |
| Drawing C4 architecture diagrams | `c4-architecture` |
| Building a FastAPI backend | `fastapi-patterns` |
| Designing or querying PostgreSQL / pgvector | `postgres-patterns` |
| Building or changing an MCP server | `mcp-server-patterns` |
| Building or debugging RAG (ChromaDB, pgvector) | `rag-pipeline-review` |
| Testing LLM / agent quality (not just code) | `eval-harness` |
| Writing Dockerfiles or docker-compose | `docker-patterns` |
| Deploying, CI/CD, health checks, rollbacks | `deployment-patterns` |
| Touching auth, user input, secrets, APIs | `security-review` |
| Parallel work in isolated branches | `using-git-worktrees` |

## 3. Tools (MCP servers and CLIs)

- **GitHub** (MCP): issues, pull requests, branches, Actions runs and code
  search. Ask before creating, merging or closing anything.
- **Postgres** (MCP, read-only): inspect the real schema, run SELECT queries,
  explain slow queries and check index health. Schema changes go through
  migrations in code, never through this tool.
- **Fetch** (MCP): read a web page or API doc as Markdown.
- **Sequential thinking** (MCP): break a hard problem into explicit steps
  before deciding.
- **Context7** (MCP): before using any library API, fetch its current docs with
  Context7 instead of relying on memory. Add "use context7" to library questions.
- **21st** (MCP): for React UI components, search 21st.dev components before
  hand-writing one.
- **Playwright** (MCP): to test the running app in a real browser.
- **Graphify** (CLI, if `graphify-out/` exists): query the code graph
  (`graphify query`, `graphify path`, `graphify explain`) instead of grepping
  file by file.
- **Strix** (CLI): run `strix --target .` before a release; fix findings with
  the `security-review` skill.
- **Langfuse**: trace every LLM call in apps that use LLMs; evals go through
  `eval-harness`.

Setup for each tool is in `docs/TOOLS.md`.

## 4. Ground rules

- Small, focused changes. One feature per branch.
- Never commit secrets. Use `.env` (git-ignored) and keep `.env.example` current.
- Don't invent APIs, files, tables or functions. Read the code or the docs first.
- Explain what you changed and why in plain language, with file links.
- Keep `docs/wiki/` up to date with `code-wiki` after big changes.

## 5. Project-specific notes

<!-- Add this project's stack, commands (install / test / run), and conventions here. -->
