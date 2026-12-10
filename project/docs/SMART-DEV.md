# smart-dev in this project

This project was set up with [smart-dev](https://github.com/hamila-dev/smart-dev).
Full guide: <https://github.com/hamila-dev/smart-dev/blob/main/docs/HOW-TO-USE.md>

| I want to... | Run / open |
|---|---|
| See the rules agents follow | `AGENTS.md` |
| Check my work like CI does | the commands in `AGENTS.md` section 4 |
| Set up MCP tools and keys | `docs/TOOLS.md` |
| Describe this project to agents | `docs/PROJECT.md` |
| See what I've learned | `docs/learning/MAP.md` (if learning mode is on) |
| Change what agents know about me | `~/.smart-dev/profile.md` |
| Get smart-dev updates | `uvx copier update --trust`, then `git diff` |
| Add a skill for this project only | `.agents/skills/<name>/SKILL.md`, then `python scripts/link-skills.py` |

Your answers to the setup questions are in `.copier-answers.yml` (don't edit by hand).
