# 0001: Ship smart-dev as a Copier template

**Context.** smart-dev was a GitHub template plus `install.sh`, which copy files
once. Projects never received later fixes (new skills, updated action SHAs,
security changes). Research (docs/research/production-ready-template.md)
compared Copier, cookiecutter + cruft, GitHub templates and agent plugins.

**Decision.** Use Copier, with the template in `project/`. Questions turn the
backend, database, frontend, LLM, MCP, workflow and learning-mode layers on or off.
Skills stay vendored in `.agents/skills/` (one source for every agent) instead
of being split into a Claude plugin, so Codex, Cursor and Gemini get the same
skills and the same update path. Licenses of vendored skills stay in `licenses/`.

**Consequences.** `copier update` 3-way-merges template changes into projects;
releases must be git tags. Files a project owns after the first copy (`src/`,
`tests/`, `pyproject.toml`, ...) are in `_skip_if_exists`. Users need `uv`
(for `uvx copier`) and `--trust` for setup tasks. A plugin marketplace could be
added later for people who want the skills without the project files.
