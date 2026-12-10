# smart-dev

My standard setup for every project and every AI coding agent (Claude Code,
Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode).

- **Same rules, skills and tools for every agent**: one `AGENTS.md`, 22 skills,
  MCP servers pre-wired for 5 agents.
- **Production-ready from the first commit**: uv, ruff, ty, pytest + coverage,
  git hooks, CI, secret and dependency scanning, CodeQL, a hardened Docker
  image, health checks, JSON logs, tracing, and DB migrations.
- **LLM and MCP projects**: Langfuse tracing, validated LLM output, DeepEval
  evals in CI, and an MCP server on SDK v2.
- **Adapts to me**: the agent does what I already know without explaining, and
  teaches what I don't (understand → apply), with concept maps.
- **Stays up to date**: it's a [Copier](https://copier.readthedocs.io) template,
  so every project can pull improvements later.

```mermaid
mindmap
  root((smart-dev))
    Agents
      AGENTS.md
      skills
      MCP configs
    Workflow
      Superpowers
      AI Blueprint
    Production
      quality gates
      CI and security
      Docker
      observability
    LLM and MCP
      Langfuse
      DeepEval
      MCP SDK v2
    Learning
      learner profile
      adaptive-teaching
```

## Quick start

Needs [uv](https://docs.astral.sh/uv/) (and Docker / Node.js 22 for some tools).

```bash
# new project
uvx copier copy --trust gh:hamila-dev/smart-dev my-app

# existing project (answer "No" to "New project?"; your code is never touched)
cd my-project && uvx copier copy --trust gh:hamila-dev/smart-dev .

# later: pull smart-dev improvements into a project
uvx copier update --trust
```

**Full guide: [docs/HOW-TO-USE.md](docs/HOW-TO-USE.md).** It covers setup
questions, the daily workflow, learning mode, everything the production layer
does, updates, GitHub setup and troubleshooting.

## Skills

| Skill | Use it for | Source |
|---|---|---|
| **adaptive-teaching** | Do what I know, teach what I don't (understand → apply) | smart-dev |
| brainstorming · writing-plans · executing-plans · subagent-driven-development | Design, plan and build one feature at a time | superpowers |
| test-driven-development · systematic-debugging · verification-before-completion | Test first, root cause before fixes, prove it before "done" | superpowers |
| requesting/receiving-code-review · using-git-worktrees · finishing-a-development-branch | Review, isolate and merge cleanly | superpowers |
| code-wiki | Explain the code + architecture, sequence, ER diagrams and a concept map | adapted from Hermes Agent |
| c4-architecture | C4 diagrams | softaworks/agent-toolkit |
| fastapi-patterns · postgres-patterns · mcp-server-patterns | Build backends, databases, MCP servers | everything-claude-code |
| rag-pipeline-review · eval-harness | RAG quality and LLM evals | everything-claude-code |
| docker-patterns · deployment-patterns · security-review | Ship safely | everything-claude-code |

## Repo layout

```
copier.yml          setup questions + which files each answer includes
project/            the template (files ending in .jinja get filled in)
scripts/gen_mcp.py  edit one MCP server list → regenerate every agent's config
docs/HOW-TO-USE.md  the guide
docs/research/      why it's built this way (sources)
docs/decisions/     decision records
CHANGELOG.md
```

## Credits

Skills are copied from MIT-licensed projects; their licenses are in
[`project/licenses/`](project/licenses/):
[superpowers](https://github.com/obra/superpowers) (Jesse Vincent),
[everything-claude-code](https://github.com/affaan-m/ECC) (Affaan Mustafa),
[agent-toolkit](https://github.com/softaworks/agent-toolkit) (softaworks),
[hermes-agent](https://github.com/NousResearch/hermes-agent) (Nous Research).
In the superpowers skills, `superpowers:` prefixes were removed so references
work in any agent.
