---
name: code-wiki
description: Explain a codebase part by part and draw its architecture as Mermaid diagrams - system flowchart, C4 levels, class diagram, request sequences, database schema (ER) and a concept mind map - written to docs/wiki/. Use when the user asks to explain the code, document the project, map the architecture, draw diagrams or schemas, or onboard onto a repo.
license: MIT (adapted from Hermes Agent code-wiki by Nous Research)
---

# Code Wiki

Turn a codebase into a wiki a human can learn from: what each part does, how the
parts connect, and pictures of the architecture. Everything is Markdown + Mermaid,
so it renders on GitHub, GitLab, Obsidian, VS Code and Notion without extra tools.

This skill produces **reference documentation** (what and how). For decisions
(why), record ADRs instead.

## When to use

- "Explain this code / this project / this module"
- "Draw the architecture", "make diagrams", "show me the database schema"
- Onboarding onto a repo, or before a big refactor
- Do NOT use for a one-function question: answer it directly.

## Output

Write into `docs/wiki/` in the project (create it). Final layout:

```
docs/wiki/
├── README.md               overview, key concepts, module map
├── concept-map.md          Mermaid mindmap of every concept and how they relate
├── architecture.md         system flowchart + data flow + design decisions
├── diagrams/
│   ├── c4.md               C4 context + container (+ component if useful)
│   ├── class-diagram.md    core types and relationships
│   ├── sequences.md        2-4 key workflows, step by step
│   └── database.md         ER diagram of the real schema (skip if no DB)
├── modules/<module>.md     one deep-dive per module
├── getting-started.md      install, run, configure
└── .codewiki-state.json    commit SHA + modules covered (for updates)
```

## Procedure

### 1. Scan the repo
- Note the commit: `git rev-parse HEAD` (or "uncommitted").
- Map the tree to depth 3, skipping `node_modules`, `.venv`, `venv`, `dist`,
  `build`, `target`, `.git`, `__pycache__`, generated and vendored code.
- Read the manifests (`pyproject.toml`, `requirements.txt`, `package.json`,
  `go.mod`, `Cargo.toml`, `pom.xml`, `docker-compose.yml`, `Dockerfile`) and the README.
- If `graphify-out/graph.json` exists (Graphify), use `graphify query` /
  `graphify explain` instead of grepping, to find what imports what.

### 2. Pick the modules
Cap the first pass at 8-10 modules. Python: packages and subsystem dirs.
JS/TS: `src/<subdir>` or workspaces. Rank big repos by how many modules import
them, then size, then README mentions. On big repos, list the modules to the user
before writing the per-module docs.

### 3. `README.md`
One self-contained paragraph on what the project is for. Then **Key Concepts**
(one line each), **Entry Points** (linked files and what runs), **Module Map**
table linking to `modules/`. Use relative links.

### 4. `concept-map.md`
A Mermaid `mindmap` with the project at the root, branches for layers
(interface, logic, data, external services, infrastructure) and leaves for real
modules and concepts. Under it, a short "How the pieces relate" list stating each
important link as a sentence ("`routes` calls `services`, which read and write
through `repositories`").

````markdown
```mermaid
mindmap
  root((Project))
    Interface
      REST API
      CLI
    Logic
      Services
      Agent graph
    Data
      PostgreSQL
      Vector store
    External
      LLM provider
```
````

### 5. `architecture.md`
2-3 paragraphs: where data enters, where it leaves, where state lives. A
**Components** list linking to module docs, then a flowchart (max ~20 nodes,
split if bigger):

````markdown
```mermaid
flowchart TD
    User([User]) --> API[FastAPI app]
    API --> Svc[Services]
    Svc --> DB[(PostgreSQL)]
    Svc -.-> LLM{{LLM API}}
```
````

Shapes: `[]` component, `[()]` storage, `{{}}` external service, `(())`/`([])`
entry point. `-->` sync call, `-.->` async/event. Then **Data Flow** as numbered
steps with file links, and **Key Design Decisions**.

### 6. `diagrams/c4.md`
If the `c4-architecture` skill is available, follow it. Otherwise write a
Mermaid `C4Context` (people, the system, external systems) and a `C4Container`
(apps, APIs, databases, queues, and the protocols between them). Add a
`C4Component` only for the most important container.

### 7. `modules/<module>.md` (one per module)
Read the 3-5 most important files of the module before writing. Sections:
**Purpose** (1-2 sentences), **Responsibilities**, **Key Files** (linked),
**Public API** (signatures, not bodies), **How it works inside**,
**Dependencies** (used by / uses), **Gotchas**. Add a small flowchart or
sequence diagram when the module has a non-obvious flow.

### 8. `diagrams/class-diagram.md`
The 5-10 most important classes, models or types (Pydantic models, ORM models,
dataclasses, interfaces) with real fields and relations. For languages without
classes, diagram structs or skip and explain in prose. Generics: `List~Tool~`.

### 9. `diagrams/sequences.md`
2-4 key workflows (e.g. "user request -> response", "agent tool call", "RAG
query"). Trace the actual call path in code, then a `sequenceDiagram` plus a
numbered walkthrough with `file:function` links. Never invent participants.

### 10. `diagrams/database.md`
Find the real schema: SQL migrations (Alembic, Prisma, Flyway, `*.sql`), ORM
models (SQLAlchemy, Django, SQLModel, Prisma, TypeORM), or vector collections.
Draw an `erDiagram` with tables, key columns with types, PK/FK, and cardinality.
Add a short table describing each entity. Skip the file if there is no database.

````markdown
```mermaid
erDiagram
    USER ||--o{ CARD : owns
    USER {
        uuid id PK
        string email
    }
    CARD {
        uuid id PK
        uuid user_id FK
        string nfc_uid
    }
```
````

### 11. `getting-started.md`
Prerequisites (pinned versions), install commands, minimum run command,
configuration files and env vars, and where to go next.

### 12. State file and report
Write `.codewiki-state.json` with `source_sha`, `generated_at` (UTC), and
`modules_documented`. Tell the user which files were written.

## Explaining style

- Concrete and domain-specific: say what the code actually does, with names.
  "This module is responsible for..." is empty.
- For each module, add one plain-language analogy in a `> 💡` callout (e.g.
  "the router is the receptionist: it reads the request and sends it to the
  right desk"). Keep it to one line.
- Link every claim to a file. Don't restate code as prose.

## Updating

If `docs/wiki/.codewiki-state.json` exists, compare its SHA with HEAD and
regenerate only modules whose files changed (`git diff --name-only <old> HEAD`),
plus any diagram that touches them.

## Pitfalls

- **Fabrication is the main failure.** Every node, table, column and call must
  exist in the source. Read before you draw.
- Max ~20 nodes per flowchart, ~50 for anything. Split large diagrams.
- Quote labels with special characters: `A["Tool / Agent"]`. Use `<br>` for
  line breaks. No parentheses inside unquoted labels.
- Don't add `%%{init}%%` theme blocks: GitHub strips them.
- When a Markdown example contains a Mermaid block, use 4-backtick outer fences.
- Skip tests, vendored and generated code as product modules.

## Verify before finishing

1. Every file has balanced fences: count of ```` ```mermaid ```` lines times 2
   equals the total ```` ``` ```` lines.
2. If `npx` is available, check each diagram parses:
   `npx -y @mermaid-js/mermaid-cli -i docs/wiki/architecture.md -o /tmp/check.md`.
3. Spot-check 3 file links and 3 schema columns against the source.
4. Module count in `modules/` matches the list from step 2.
