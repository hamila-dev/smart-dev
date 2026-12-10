# Tools setup

One-time setup on your machine. The configs in this repo already point every
agent at these tools; you only need to install them and add keys to `.env`.

| Tool | What it does | Type | Key needed |
|---|---|---|---|
| GitHub | Issues, PRs, branches, Actions, code search | MCP | GitHub token |
| Postgres | Read-only schema, queries, query plans, index health | MCP | Database URL |
| Fetch | Read any web page as Markdown | MCP | No |
| Sequential thinking | Step-by-step reasoning on hard problems | MCP | No |
| Context7 | Current library docs for the agent | MCP | No (optional for higher limits) |
| 21st | React UI components | MCP | Yes, free |
| Playwright | Agent drives a real browser to test the app | MCP | No |
| Graphify | Codebase → queryable knowledge graph | CLI + skill | No for code |
| Strix | AI pentesting of code / app / API | CLI | LLM key |
| Langfuse | Traces, prompt versions, eval scores for LLM apps | SDK | Yes, free tier or self-host |

## MCP servers

All seven are general-purpose: they work in any project with no per-project
setup except the database URL.

Needs Node.js 18+ (for `npx`), Docker (for Postgres) and `uv` (for `uvx`: `curl -LsSf https://astral.sh/uv/install.sh | sh`
or `pip install uv`). Already configured for:

| Agent | File |
|---|---|
| Claude Code | `.mcp.json` |
| Cursor | `.cursor/mcp.json` |
| VS Code / GitHub Copilot | `.vscode/mcp.json` |
| Gemini CLI | `.gemini/settings.json` |
| Codex | copy `mcp/codex.toml` into `~/.codex/config.toml` |

1. Create the keys:
   - **GitHub**: a fine-grained token at
     https://github.com/settings/personal-access-tokens with access to your
     repos (Contents, Issues, Pull requests, Actions).
   - **21st**: a free key at https://21st.dev/mcp.
2. Put them in your shell environment so every project gets them. In
   `~/.bashrc` or `~/.zshrc`:
   ```bash
   export GITHUB_PERSONAL_ACCESS_TOKEN=...
   export API_KEY_21ST=...
   ```
   VS Code asks for each value on first start instead and stores it securely.
3. **Postgres** is per project and runs in Docker (Docker Desktop must be
   running; first start pulls `crystaldba/postgres-mcp`). Set `DATABASE_URI`
   (e.g. in the project's `.env`, then `set -a; source .env; set +a` before
   starting the agent). `localhost` in the URL is remapped to your machine
   automatically. It runs in **restricted (read-only)** mode. To let the agent write, change
   `--access-mode=restricted` to `--access-mode=unrestricted`, only for a
   local dev database.
4. Restart your agent. In Claude Code, run `/mcp` to see them connected.

To add or remove a server for every agent at once, edit the list in
`scripts/gen_mcp.py` and run `python3 scripts/gen_mcp.py`.

Optional, add when a project needs it: **Sentry** (`https://mcp.sentry.dev/mcp`,
sign-in in the browser) for production errors, and **Docker** (Docker Desktop's
MCP Toolkit) for managing containers.

Using it: add "use context7" to questions about a library; ask for a UI
component and the agent will search 21st first.

## Graphify

Needs Python 3.11+ and `uv` (or `pipx`).

```bash
uv tool install graphifyy                       # or: pipx install graphifyy
graphify install --project --platform agents     # skill into .agents/skills (any agent)
graphify install                                 # also Claude Code hooks (optional)
```

Then in your agent: `/graphify .` (Codex: `$graphify .`). It writes
`graphify-out/graph.html` (open in a browser), `GRAPH_REPORT.md` and
`graph.json`. `graphify-out/` is git-ignored.

## Strix

```bash
curl -sSL https://strix.ai/install | bash      # or: pipx install strix-agent
export STRIX_LLM="openrouter/<model>"           # any LiteLLM model string
export LLM_API_KEY="..."
strix --target .                                # scan this repo
strix --target http://localhost:8000            # scan the running app
```

Docker must be running (Strix uses a sandbox container). Run it before every
release, then fix findings with the `security-review` skill.

## Langfuse

For any project that calls an LLM.

1. Create a project at https://cloud.langfuse.com (or self-host with Docker:
   https://langfuse.com/self-hosting).
2. Put `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_HOST` in `.env`.
3. `pip install langfuse`, then wrap LLM calls with `@observe()` or use the
   LangChain / LangGraph callback handler.
4. Use `eval-harness` to define evals and log scores to Langfuse.

## Diagrams

`code-wiki` writes Mermaid diagrams to `docs/wiki/`. They render on GitHub, in
Obsidian and in VS Code (with a Mermaid preview extension). To export images:

```bash
npx -y @mermaid-js/mermaid-cli -i docs/wiki/architecture.md -o docs/wiki/architecture.svg
```
