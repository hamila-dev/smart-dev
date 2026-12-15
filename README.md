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

## Everything included

```mermaid
%%{init: {"theme": "base", "themeVariables": {
  "fontFamily": "ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif",
  "primaryColor": "#111827", "primaryTextColor": "#FFFFFF", "primaryBorderColor": "#111827",
  "cScale0": "#111827", "cScaleLabel0": "#FFFFFF",
  "cScale1": "#6366F1", "cScaleLabel1": "#FFFFFF",
  "cScale2": "#0EA5E9", "cScaleLabel2": "#FFFFFF",
  "cScale3": "#8B5CF6", "cScaleLabel3": "#FFFFFF",
  "cScale4": "#14B8A6", "cScaleLabel4": "#FFFFFF",
  "cScale5": "#EC4899", "cScaleLabel5": "#FFFFFF",
  "cScale6": "#F59E0B", "cScaleLabel6": "#1F2937",
  "cScale7": "#10B981", "cScaleLabel7": "#FFFFFF",
  "cScale8": "#F43F5E", "cScaleLabel8": "#FFFFFF",
  "cScale9": "#3B82F6", "cScaleLabel9": "#FFFFFF",
  "cScale10": "#65A30D", "cScaleLabel10": "#FFFFFF",
  "cScale11": "#64748B", "cScaleLabel11": "#FFFFFF"
}}}%%
mindmap
  root((✨ smart-dev))
    b1(🤖 Agents)
      n2(AGENTS.md rules)
      n3(CLAUDE.md imports AGENTS.md)
      n4(Claude Code)
      n5(Codex)
      n6(Cursor)
      n7(Gemini CLI)
      n8(Copilot and VS Code)
    b9(🧭 Workflow)
      n10(brainstorming)
      n11(writing-plans)
      n12(executing-plans)
      n13(subagent-driven-development)
      n14(test-driven-development)
      n15(systematic-debugging)
      n16(verification-before-completion)
      n17(code review)
      n18(worktrees and clean merges)
      n19(or AI Blueprint instead)
    b20(🎓 Learning)
      n21(adaptive-teaching skill)
      n22(learner profile)
      n23(known: just do it)
      n24(new: understand then apply)
      n25(lessons and concept map)
    b26(🔌 MCP tools)
      n27(GitHub)
      n28(Postgres read-only)
      n29(Context7 docs)
      n30(21st UI components)
      n31(Playwright browser)
      n32(Fetch)
      n33(Sequential thinking)
    b34(🧠 Know)
      n35(code-wiki)
      n36(c4-architecture)
      n37(Graphify code graph)
    b38(🛠️ Build)
      n39(fastapi-patterns)
      n40(postgres-patterns)
      n41(mcp-server-patterns)
      n42(uv and uv.lock)
      n43(Alembic migrations)
      n44(MCP server SDK v2)
    b45(✅ Prove)
      n46(ruff lint and format)
      n47(ty type checks)
      n48(pytest and coverage gate)
      n49(eval-harness)
      n50(rag-pipeline-review)
      n51(DeepEval LLM evals)
    b52(🔒 Secure)
      n53(security-review)
      n54(gitleaks secrets)
      n55(pip-audit CVEs)
      n56(CodeQL)
      n57(Trivy image scan)
      n58(zizmor workflow lint)
      n59(Strix pentest)
      n60(Dependabot updates)
    b61(🚀 Ship)
      n62(prek git hooks)
      n63(GitHub Actions CI)
      n64(docker-patterns)
      n65(deployment-patterns)
      n66(non-root Docker image)
      n67(health and ready checks)
    b68(📈 Watch)
      n69(structlog JSON logs)
      n70(OpenTelemetry tracing)
      n71(Langfuse LLM traces)
    b72(🔄 Update)
      n73(Copier template)
      n74(copier update)
```

## Quick start

Needs [uv](https://docs.astral.sh/uv/) (plus Docker / Node.js 22 for some tools).

```bash
# new project
uvx copier copy --trust gh:hamila-dev/smart-dev my-app

# existing project (answer "No" to "New project?"; your code is never touched)
cd my-project && uvx copier copy --trust gh:hamila-dev/smart-dev .

# later: pull smart-dev improvements into a project
uvx copier update --trust
```

# How to use it

1. [Install the tools once](#1-install-the-tools-once)
2. [Start a new project](#2-start-a-new-project)
3. [Add smart-dev to an existing project](#3-add-smart-dev-to-an-existing-project)
4. [Working day to day](#4-working-day-to-day)
5. [Learning mode](#5-learning-mode)
6. [What the production layer does](#6-what-the-production-layer-does)
7. [LLM and MCP projects](#7-llm-and-mcp-projects)
8. [Get smart-dev updates in your projects](#8-get-smart-dev-updates-in-your-projects)
9. [Choosing a workflow: Superpowers vs AI Blueprint](#9-choosing-a-workflow-superpowers-vs-ai-blueprint)
10. [One-time GitHub setup per repo](#10-one-time-github-setup-per-repo)
11. [Changing smart-dev itself](#11-changing-smart-dev-itself)
12. [Troubleshooting](#12-troubleshooting)
13. [Skills included](#skills)

## 1. Install the tools once

| Tool | Why | Install |
|---|---|---|
| **uv** | Python, packages, and runs Copier | `curl -LsSf https://astral.sh/uv/install.sh \| sh` (Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 \| iex"`) |
| **git** | Copier uses it for updates | already installed |
| **Docker** | Postgres, the app image, the Postgres MCP | Docker Desktop |
| **Node.js 22+** | MCP servers via `npx`, AI Blueprint, frontends | nodejs.org or `nvm` |

You don't install Copier: `uvx copier ...` downloads and runs it on the fly.

Then the one-time MCP and tool keys: see `docs/TOOLS.md` in any generated
project (GitHub token, 21st key, Langfuse keys).

## 2. Start a new project

```bash
uvx copier copy --trust gh:hamila-dev/smart-dev my-app
cd my-app
```

`--trust` lets smart-dev run its setup steps: `git init`, create your learner
profile, `uv lock`, and optionally install AI Blueprint. Copier asks a few
questions:

| Question | Pick | What it changes |
|---|---|---|
| Project name | `Kidolens` | names, Python package (`kidolens`) |
| New project? | **yes** | adds example app code + tests (no = section 3) |
| Python / FastAPI backend? | yes | pyproject, src/, tests/, Dockerfile, CI |
| PostgreSQL + Alembic? | yes if you store data | db.py, migrations/, `/ready` checks the DB |
| React frontend? | yes if `./frontend` | CI job for pnpm lint / typecheck / test / build |
| Calls an LLM? | yes for RAG / agents | Langfuse tracing, `/ask` example, DeepEval evals |
| MCP server? | yes for e.g. Qindil | `mcp_server.py` + in-process tests |
| Workflow | Superpowers (default) | see section 9 |
| Learning mode? | yes | section 5 |
| Python version / coverage | 3.13 / 80 | CI fails under the coverage % |

Then:

```bash
cp .env.example .env        # fill in keys
uv sync                     # creates .venv from uv.lock
uv run prek install         # git hooks run on every commit
uv run pytest               # all green, coverage >= 80%
uv run uvicorn kidolens.main:app --reload    # http://localhost:8000/docs
```

Create the GitHub repo, push, and do section 10 once.

**What you get** (new project, backend + DB + LLM + MCP):

```
my-app/
├── AGENTS.md                 rules for every agent (workflow, skills, gates)
├── CLAUDE.md                 "@AGENTS.md" so Claude Code reads the same rules
├── .agents/skills/           skills (open SKILL.md format)
├── .claude/skills/           one link per skill (Claude Code reads only this)
├── .claude/settings.json     blocks reading .env and force-pushing
├── .mcp.json .cursor/ .vscode/ .gemini/ mcp/codex.toml   MCP for each agent
├── pyproject.toml            deps + ruff + ty + pytest + coverage config
├── uv.lock                   exact versions (commit it)
├── src/my_app/
│   ├── main.py               app, lifespan, request IDs, /health, /ready, /ask
│   ├── config.py             settings from env vars (pydantic-settings)
│   ├── logging.py            JSON logs (structlog)
│   ├── observability.py      OpenTelemetry (on when OTEL endpoint is set)
│   ├── db.py                 async SQLAlchemy engine + session
│   ├── llm.py                traced LLM call, output validated by Pydantic
│   └── mcp_server.py         MCP tools
├── tests/                    fast tests (no network, no LLM bill)
├── evals/                    LLM quality evals (DeepEval) + goldens.json
├── migrations/ alembic.ini   database migrations
├── Dockerfile compose.yaml   multi-stage non-root image, app + Postgres
├── .pre-commit-config.yaml   hooks: ruff, uv-lock, gitleaks, zizmor
├── .github/workflows/        ci.yml, security.yml, evals.yml
├── .github/dependabot.yml    weekly grouped updates
└── docs/                     PROJECT.md, TOOLS.md, decisions/, wiki/, learning/
```

## 3. Add smart-dev to an existing project

```bash
cd my-existing-project
git status                    # commit first, so you can review what changes
uvx copier copy --trust gh:hamila-dev/smart-dev .
```

Answer **No** to "New project?". Your code, `pyproject.toml` and `README.md` are
never touched. If a file already exists (e.g. `.env.example`), Copier asks
before replacing it. Answer **n** and merge by hand.

After that:
1. Check that `Dockerfile` and `.github/workflows/ci.yml` match your project.
   They assume uv and a `src/<package>/main.py` app. Adjust the paths, or delete
   them if they don't apply.
2. Not on uv yet? `uv init --bare` then `uv add` your dependencies, and add
   the dev tools: `uv add --dev ruff ty pytest pytest-cov prek`.
3. Fill in `docs/PROJECT.md` (stack, architecture, conventions).
4. `git diff` → commit.

## 4. Working day to day

Open your agent in the project folder. It reads `AGENTS.md` by itself.

```mermaid
flowchart LR
  A[Describe the feature] --> B[brainstorming<br/>agree on design]
  B --> C[writing-plans<br/>small tasks]
  C --> D[executing-plans<br/>TDD: test first]
  D --> E{Quality gates<br/>AGENTS.md §4}
  E -- fail --> F[systematic-debugging] --> D
  E -- pass --> G[code review] --> H[PR → CI green → merge]
```

**The quality gates** are the definition of "done". The agent must run them
before saying it's finished, and CI runs them again on every PR:

```bash
uv sync --locked              # lockfile matches pyproject
uv run ruff format --check .  # formatting
uv run ruff check .           # lint + security rules (bandit "S")
uv run ty check               # types (Astral's ty 1.x, warnings = errors)
uv run pytest                 # tests + coverage gate
uv run prek run --all-files   # hooks: secrets, lockfile, workflow security
```

**Useful prompts:**
- *"Use code-wiki to explain this project and draw its architecture and DB schema."*
- *"Add a `notes` table with an Alembic migration and CRUD endpoints, TDD."*
- *"Review this branch with security-review before I open the PR."*
- *"Why is this test failing? Use systematic-debugging."*

## 5. Learning mode

If a step uses something you know, just do it. If you don't know it,
first help you understand it, then apply it. That's exactly what it does.

```mermaid
flowchart TD
  S[Agent is about to do a step] --> C[List the concepts it uses<br/>e.g. python.tooling.uv]
  C --> P{Level in your profile?}
  P -- known --> K[Do it silently]
  P -- learning --> L[One-line reminder<br/>you write the core part]
  P -- new --> N[1 Understand: what, analogy, why, mini mind map<br/>2 Apply: agent does a worked example<br/>3 Your turn: one TODO human, 5-10 lines<br/>4 Check: one question<br/>5 Link: note + concept map]
  P -- not listed --> Q[Asks once: do you know X?]
  Q --> P
```

**Your profile** lives at `~/.smart-dev/profile.md` and is shared by all your
projects, so once you know `uv`, no project explains it again. It was created
from your stack: FastAPI, LangGraph, RAG, Docker and the rest are `known`. The
production tools smart-dev adds (uv, ruff, ty, prek, Alembic, Langfuse,
DeepEval, OpenTelemetry...) start as `new`. **Open it and change anything you
already know.**

```yaml
concepts:
  python.fastapi: known          # agent never explains FastAPI
  python.tooling.uv: new         # first time: full lesson
  db.migrations.alembic: learning  # reminder + you write the migration
```

**Example: what a `new` step looks like**

> **Understand.** `uv.lock` records the *exact* version of every package.
> *Analogy:* `pyproject.toml` is your shopping list ("milk"); `uv.lock` is the
> receipt (which brand, size and price you actually got). *Why here:* CI and
> Docker must install exactly what you tested.
> *(mini mind map linking pyproject.toml → uv.lock → `uv sync --locked`)*
>
> **Apply.** The agent adds the dependency and commits the lockfile.
>
> **Your turn.** `TODO(human)` in `ci.yml`: add the step that fails CI if
> the lockfile is out of date. *Hint:* one `uv` command, one flag.
>
> **Check.** "CI says the lockfile needs updating. What do you run locally?"

**Where lessons go:** `docs/learning/<concept>.md`, plus one line in
`docs/learning/MAP.md`. During setup you can point this at your Obsidian vault
(e.g. `~/Documents/obsidian/AI Engineering/learning`), and Claude Code gets
access to that folder; the notes use `[[wikilinks]]`, so
the graph view shows how concepts connect.

**Levels move with you.** At the end of a session the agent proposes changes
(`new → learning` after one lesson, `learning → known` after 2-3 uses without
help, down one level if you needed an explanation again). Nothing changes
until you confirm. Say **"just do it"** any time to skip a lesson; that step
doesn't count as practice.

Why it's built this way: explanations help beginners but slow down people who
already know the topic (the *expertise reversal effect*). Doing one part
yourself and answering one question makes it stick (worked examples, retrieval
practice). A 2026 study found that learners who let AI do everything scored
much lower than those who asked it questions while they coded. The research is
in [`docs/research/`](docs/research/).

## 6. What the production layer does

| Area | What's set up | Where |
|---|---|---|
| Dependencies | `uv` + committed `uv.lock`; CI and Docker install with `--locked` | pyproject.toml |
| Lint + format | ruff: errors, import order, bugbear, modern syntax, **bandit security (S)**, async pitfalls, no `print` | `[tool.ruff]` |
| Types | `ty` 1.x, warnings fail the build | `[tool.ty]` |
| Tests | pytest + anyio + httpx in-process client; coverage gate | `[tool.pytest]` |
| Git hooks | prek (fast pre-commit): ruff, uv-lock, **gitleaks** (secrets), **zizmor** (workflow security) | .pre-commit-config.yaml |
| CI | gates + `pip-audit` (known CVEs) + Docker build + **Trivy** image scan + zizmor | ci.yml |
| Security | **gitleaks** history scan, **CodeQL** (Python, JS/TS, Actions), weekly | security.yml |
| Supply chain | every action **pinned to a commit SHA**; Dependabot (uv, actions, Docker, npm) weekly, grouped, 7-day cooldown | dependabot.yml |
| Container | multi-stage uv build, slim runtime, **non-root**, `HEALTHCHECK`, exec-form CMD (clean shutdown) | Dockerfile |
| Runtime | `/health` (alive) vs `/ready` (dependencies OK → else 503), request ID on every log line and response | main.py |
| Config | env vars → typed `Settings` (pydantic-settings), secrets as `SecretStr` | config.py |
| Logs | JSON lines in prod, readable in dev (`LOG_JSON=false`) | logging.py |
| Tracing | OpenTelemetry for FastAPI, on when `OTEL_EXPORTER_OTLP_ENDPOINT` is set | observability.py |
| Database | async SQLAlchemy + Alembic migrations | db.py, migrations/ |
| Agent safety | Claude can't read `.env` / keys or force-push; Postgres MCP is read-only | .claude/settings.json, .mcp.json |

```mermaid
flowchart LR
  dev[git commit] -->|prek hooks| push[git push / PR]
  push --> ci[CI: gates + pip-audit]
  ci --> img[Docker build + Trivy]
  push --> sec[Security: gitleaks + CodeQL]
  ci & img & sec --> merge{All green?}
  merge -- yes --> main[merge to main]
  dep[Dependabot weekly] --> push
```

## 7. LLM and MCP projects

**LLM apps** (`llm_app = yes`):
- `llm.py` calls any **OpenAI-compatible** API (Ollama by default, so it works
  offline; switch `LLM_BASE_URL` for OpenAI or a LiteLLM proxy).
- Every call is traced by **Langfuse v5** (prompt, tokens, cost, latency) when
  `LANGFUSE_*` keys are set. Traces are flushed on shutdown.
- Model output is **untrusted**: it's parsed by a Pydantic model, so bad output
  returns a clean 502, not a crash or an injection.
- Two levels of tests:
  - `tests/test_llm.py` uses a fake client: free, fast, runs on every PR.
  - `evals/` uses **DeepEval** with an LLM judge against `evals/goldens.json`:
    costs money, so it runs nightly, by hand, or on PRs labelled
    `run-evals`. Run locally with `uv run pytest evals -m eval --no-cov`.
  - Every time you fix a wrong answer, add it to `goldens.json`.

**MCP servers** (`mcp_server = yes`):
- `mcp_server.py` uses the **MCP Python SDK v2** (`MCPServer`), which follows
  the stateless 2026-07-28 spec. Run it with
  `uv run python -m <package>.mcp_server`.
- Tests connect in-process (`Client(server)`), through the real protocol, with
  no network.
- For a remote (HTTP) server, the spec requires OAuth 2.1. Read the
  `mcp-server-patterns` skill before exposing it.

## 8. Get smart-dev updates in your projects

When smart-dev improves (a new skill, a newer action SHA, a better Dockerfile),
pull it into any project:

```bash
cd my-app
git status                      # start clean
uvx copier update --trust       # re-asks only new questions
git diff                        # review
uv run pytest && git commit -am "chore: update smart-dev"
```

Copier remembers your answers in `.copier-answers.yml` (**don't edit it by
hand**). It does a 3-way merge: your own edits to `AGENTS.md`, CI or the
Dockerfile are kept, and a conflict shows up as normal git conflict markers.
Files that are yours after the first copy are never touched by updates: `src/`,
`tests/`, `pyproject.toml`, `README.md`, `docs/PROJECT.md`, `.env.example`,
`evals/goldens.json`.

Want to change an answer (e.g. add the LLM layer later)?
`uvx copier update --trust -d llm_app=true`. That adds the tracing CI and
evals workflow. The app code isn't re-added (it's yours), so ask the agent to
add `llm.py` following the template.

## 9. Choosing a workflow: Superpowers vs AI Blueprint

| | Superpowers (default) | AI Blueprint |
|---|---|---|
| Best for | any project, labs, short builds, smart-dev itself | long product builds with a feature list |
| How | brainstorm → plan → TDD → review, per task | `/feature → /implement → /check → /audit → /complete` from `blueprint/build-plan.md` |
| Memory between sessions | plans in docs | specs, history and findings in `blueprint/` |
| Cost | none | more ceremony per feature, Node 22 |

You can't run both: they would both try to plan the same work. With
Blueprint, smart-dev removes the overlapping Superpowers skills and keeps TDD,
debugging and verification as helpers inside Blueprint's steps (rules are at
the bottom of `AGENTS.md`). After setup, run `/onboard` in your agent, then
write `blueprint/build-plan.md`.

## 10. One-time GitHub setup per repo

1. **Settings → Code security**: turn on Dependabot alerts + security updates,
   secret scanning + push protection.
2. **Settings → Branches → main**: require PRs and the `CI` checks to pass.
3. **Organization repos only**: get a free gitleaks key and add the
   `GITLEAKS_LICENSE` secret (personal repos don't need it).
4. **LLM apps**: add secrets `OPENAI_API_KEY` (eval judge), `LLM_BASE_URL`,
   `LLM_API_KEY`, `LLM_MODEL`, and the `LANGFUSE_*` keys; create a `run-evals`
   label.

## 11. Changing smart-dev itself

```
copier.yml          setup questions + which files each answer includes
project/            the template (files ending in .jinja get filled in)
scripts/gen_mcp.py  edit one MCP server list → regenerate every agent's config
scripts/after_copy.py  setup steps Copier runs after a copy (Windows, macOS, Linux)
docs/research/      why it's built this way (sources)
docs/decisions/     decision records
CHANGELOG.md
```

The template lives in `project/`. Files ending in `.jinja` are filled in with
the answers; `copier.yml` holds the questions and which files each answer
includes.

| To... | Do |
|---|---|
| Add a skill | put it in `project/.agents/skills/<name>/SKILL.md` (only `name`, `description`, `license`, `metadata` in the frontmatter), run `python3 project/scripts/link-skills.py`, add a row to the AGENTS.md skills table |
| Add an MCP server for all agents | edit `SERVERS` in `scripts/gen_mcp.py`, run `python3 scripts/gen_mcp.py` |
| Bump action SHAs / hook versions | Dependabot PRs on generated projects show the new SHAs; copy them into `project/.github/` |
| Test your change | `uvx copier copy --trust --defaults -d project_name=Test . /tmp/test` then run the quality gates in `/tmp/test` |
| Release | commit, then `git tag v2.1.0 && git push --tags`. Projects get it with `copier update` |

Use semantic version tags: Copier updates to the newest tag. Record big
changes in `CHANGELOG.md`.

## 12. Troubleshooting

| Problem | Fix |
|---|---|
| Windows: `.claude/skills` entries are tiny text files | Happens when you clone a project made on Linux or macOS. Run `python scripts/link-skills.py` (copies if it can't link), or enable Developer Mode + `git config core.symlinks true` |
| `uv sync --locked` fails in CI | you changed `pyproject.toml` without relocking: `uv lock` and commit `uv.lock` |
| First `prek run` is slow | it downloads Go once to build the gitleaks hook |
| zizmor hook complains about GitHub API access | it runs online audits when `GH_TOKEN` is set. Unset it or run `zizmor --offline` |
| Coverage gate fails | add tests, or lower `--cov-fail-under` in pyproject.toml if you have a reason |
| `/ready` returns 503 | a dependency is down (e.g. Postgres): `docker compose up db` |
| AI Blueprint step failed during setup | run `npx create-ai-blueprint@1.17.0` yourself later; smart-dev's rules stay in AGENTS.md |
| Copier: "template is dirty" | you're copying from a local clone with uncommitted changes, which is fine for testing |
| Agent ignores the rules | check it opened the project root (where AGENTS.md is). Claude Code: `/memory` shows loaded files |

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

## Credits

Skills are copied from MIT-licensed projects; their licenses are in
[`project/licenses/`](project/licenses/):
[superpowers](https://github.com/obra/superpowers) (Jesse Vincent),
[everything-claude-code](https://github.com/affaan-m/ECC) (Affaan Mustafa),
[agent-toolkit](https://github.com/softaworks/agent-toolkit) (softaworks),
[hermes-agent](https://github.com/NousResearch/hermes-agent) (Nous Research).
In the superpowers skills, `superpowers:` prefixes were removed so references
work in any agent.
