# smart-dev

My standard AI development setup, for every project and every coding agent
(Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode...).

One workflow, a focused set of skills, and pre-wired tools, so any agent builds
the same way: **plan → build → prove, one feature at a time**.

## How it fits together

```mermaid
mindmap
  root((smart-dev))
    Workflow
      brainstorming
      writing-plans
      executing-plans
      test-driven-development
      systematic-debugging
      verification-before-completion
      code review
    Daily MCP tools
      GitHub
      Postgres read-only
      Fetch
      Sequential thinking
    Know
      Context7 docs
      Graphify code graph
      code-wiki explanations
      c4-architecture diagrams
    Build
      fastapi-patterns
      postgres-patterns
      mcp-server-patterns
      21st UI components
    Prove
      eval-harness
      rag-pipeline-review
      Playwright browser tests
      security-review
      Strix pentest
    Ship
      docker-patterns
      deployment-patterns
    Watch
      Langfuse traces
```

## What's inside

```
AGENTS.md              rules every agent reads (workflow + which skill when)
CLAUDE.md              points Claude Code to AGENTS.md
.agents/skills/        all skills, in the open Agent Skills format (SKILL.md)
.claude/skills         link to .agents/skills for Claude Code
.mcp.json              MCP servers for Claude Code
.cursor/mcp.json       ... for Cursor
.vscode/mcp.json       ... for VS Code / Copilot
.gemini/settings.json  ... for Gemini CLI (also loads AGENTS.md)
mcp/codex.toml         ... for Codex (copy into ~/.codex/config.toml)
scripts/gen_mcp.py     edit one server list, regenerate all agent configs
docs/TOOLS.md          one-time setup: MCP servers, Graphify, Strix, Langfuse
docs/decisions/        decision records (why things are the way they are)
docs/wiki/             generated code explanations and diagrams
scripts/install.sh     add all of this to an existing project
```

## Use it

**New project:** on GitHub, click **Use this template** on this repo.

**Existing project:**

```bash
git clone https://github.com/hamila-dev/smart-dev ~/smart-dev
~/smart-dev/scripts/install.sh /path/to/your/project
```

It only adds missing files and never overwrites yours.

Then:
1. Fill in section 5 of `AGENTS.md` (stack, commands, conventions).
2. `cp .env.example .env` and add your keys.
3. Do the one-time tool setup in [`docs/TOOLS.md`](docs/TOOLS.md).

**Windows:** `.claude/skills` is a symlink. Clone with
`git clone -c core.symlinks=true ...` (needs Developer Mode), or copy
`.agents/skills` to `.claude/skills`.

## MCP servers (every agent)

| Server | Use it for |
|---|---|
| GitHub | Issues, PRs, branches, Actions, code search |
| Postgres | Read-only schema, queries, query plans, index health |
| Context7 | Current docs for any library |
| 21st | React UI components |
| Playwright | Test the app in a real browser |
| Fetch | Read a web page as Markdown |
| Sequential thinking | Step-by-step reasoning on hard problems |

## Skills

| Skill | Use it for | Source |
|---|---|---|
| brainstorming | Agree on the design before coding | superpowers |
| writing-plans | Break a design into small tasks | superpowers |
| executing-plans | Work through the plan step by step | superpowers |
| subagent-driven-development | Same, with sub-agents per task | superpowers |
| test-driven-development | Failing test first, then code | superpowers |
| systematic-debugging | Root cause before fixes | superpowers |
| verification-before-completion | Prove it works before saying "done" | superpowers |
| requesting-code-review / receiving-code-review | Review before merge | superpowers |
| using-git-worktrees / finishing-a-development-branch | Clean branches and merges | superpowers |
| **code-wiki** | Explain each part of the code + architecture, sequence, class, ER diagrams and a concept map | adapted from Hermes Agent |
| c4-architecture | C4 context / container / component diagrams | softaworks/agent-toolkit |
| fastapi-patterns | FastAPI backends | everything-claude-code |
| postgres-patterns | PostgreSQL and pgvector | everything-claude-code |
| mcp-server-patterns | Building MCP servers | everything-claude-code |
| rag-pipeline-review | Chunking, embeddings, retrieval quality | everything-claude-code |
| eval-harness | Evals for LLM and agent features | everything-claude-code |
| docker-patterns | Dockerfiles and compose | everything-claude-code |
| deployment-patterns | CI/CD, health checks, rollbacks | everything-claude-code |
| security-review | Auth, input, secrets, OWASP | everything-claude-code |

Try it: ask your agent *"Use code-wiki to explain this project and draw its
architecture and database schema."*

## Credits

Skills are copied from MIT-licensed projects; their licenses are in
[`licenses/`](licenses/):
[superpowers](https://github.com/obra/superpowers) (Jesse Vincent),
[everything-claude-code](https://github.com/affaan-m/ECC) (Affaan Mustafa),
[agent-toolkit](https://github.com/softaworks/agent-toolkit) (softaworks),
[hermes-agent](https://github.com/NousResearch/hermes-agent) (Nous Research).
In the superpowers skills, `superpowers:` prefixes were removed so references
work in any agent.
