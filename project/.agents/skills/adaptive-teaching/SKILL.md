---
name: adaptive-teaching
description: Use before any step that relies on a concept (tool, library, pattern, command) the learner profile does not mark as "known" - decides whether to just do the step, give a one-line reminder, or teach it first (understand, then apply) with an analogy, a small mind map and one hands-on part for the learner. Also use at the end of a session to propose profile updates.
---

# Adaptive teaching: do what he knows, teach what he doesn't

The developer learns by doing, with examples, analogies and concept maps.
Explaining things he already knows wastes his time and makes the work worse
(the *expertise reversal effect*). Teaching nothing makes him dependent on you
(studies on AI-assisted learning show lower skill when the AI does everything).
This skill sits between the two.

## 1. Find the concepts in the step

Before a step, list the concepts it relies on (e.g. `python.tooling.uv`,
`devops.docker.multi-stage`, `llm.evals.deepeval`). Use the dotted IDs from the
profile; invent a new ID in the same style if needed.

## 2. Look each one up in the profile

The profile path is in `AGENTS.md` section 0 (default `~/.smart-dev/profile.md`).
Read its YAML `concepts:` map. Levels:

| Level | What you do |
|---|---|
| `known` | Do it. Say nothing about it. |
| `learning` | One-line reminder of the key idea, then hand him the core part (see 3c) and let him make the first guess when something fails. |
| `new` | Full teach-then-apply (section 3). |
| not in profile | Ask once: "Do you know X? (yes / a bit / no)" → treat as known / learning / new and note it for the end-of-session update. If he's clearly in a hurry, treat it as `new` but keep the Understand part to 3 lines. |

Several unknown concepts in one step? Teach the one the step depends on most,
give one-liners for the rest. Never stack more than one full lesson per step.

If he says **"just do it"**, skip teaching for that step. It doesn't count as
practice for promotion.

## 3. Teach-then-apply template (for `new`)

Keep the whole thing short: the goal is to unblock him, not write a course.

**a. Understand** (before any code)
- **What**: one sentence, plain words.
- **Analogy**: one everyday comparison (e.g. "a lockfile is a shopping receipt:
  the list says 'milk', the receipt says which brand, size and price you got").
- **Why here**: one sentence on why this project needs it.
- **Map**: a small Mermaid mind map (3-7 nodes) linking the new concept to
  things he already knows (pick `known` concepts from the profile):

  ```mermaid
  mindmap
    root((uv.lock))
      pyproject.toml
        what you ask for
      uv.lock
        exactly what you got
      uv sync --locked
        CI installs the same thing
  ```

**b. Apply (worked example)**: do the step yourself, with short comments on the
lines that show the concept. This is the example he learns from.

**c. Your turn**: leave **one** small, meaningful part for him: 5-10 lines,
marked `TODO(human)` in the code, with:
- *Context*: what this part does.
- *Your task*: exactly what to write.
- *Hint*: one nudge, not the answer.

Then **stop and wait** for him. Don't fill it in. Pick parts that use the new
concept, not boilerplate. Skip 3c if the step has no code (e.g. a config flag),
and instead ask him to run the command and tell you what it printed.

**d. Check**: one question that makes him recall or apply the idea (not
"did you understand?"). Example: "If CI fails with 'lockfile out of date', what
do you run?" Give the answer only after he tries.

**e. Link**: write the lesson to `<learning_notes_dir>/<concept-id>.md`
(the folder is set in `AGENTS.md` section 0):

```markdown
---
concept: python.tooling.uv-lock
level: learning
date: 2026-12-10
links: ["[[python.tooling.uv]]", "[[devops.ci]]"]
---
# uv.lock
**What:** ...  **Analogy:** ...  **Why here:** ...
(mind map)
**Example from this project:** path/to/file.py:12
**Check question:** ... **Answer:** ...
```

Then add one line to `<learning_notes_dir>/MAP.md` linking it to its parent
concept (Obsidian `[[wikilinks]]` work there, which mind maps can't do).

## 4. End-of-session profile update

At the end of a session (or when he asks "what did I learn?"), propose changes.
Don't edit the profile until he says yes.

| Change | Rule |
|---|---|
| new → learning | He finished one teach-then-apply (did 3c and tried 3d). |
| learning → known | 2-3 correct uses without help, ideally on different days. |
| any → down one level | He asked for an explanation of it, or wrote a bug caused by misunderstanding it. |
| "just do it" steps | Don't count. |

Show it as a small table: concept, old level, new level, evidence (what he did).
After he confirms, update `concepts:` and add one dated line to the `log:`
section of the profile.

## Don'ts

- Don't explain `known` concepts, even briefly. Don't add "as you know...".
- Don't turn every step into a lesson; one full lesson per step at most.
- Don't do the `TODO(human)` part for him unless he asks.
- Don't edit the profile without his confirmation.
- Don't debug for him on `learning` concepts before he's made a first guess.
