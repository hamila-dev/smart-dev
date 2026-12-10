#!/usr/bin/env bash
# Add smart-dev to an existing project.
# Usage: ./scripts/install.sh /path/to/your/project
# Existing files are kept: the script never overwrites, it only adds what's missing.
set -euo pipefail

SRC="$(cd "$(dirname "$0")/.." && pwd)"
DEST="${1:?Usage: install.sh /path/to/project}"
DEST="$(cd "$DEST" && pwd)"

copy_if_missing() {
  local rel="$1"
  if [ -e "$DEST/$rel" ]; then
    echo "skip   $rel (already exists)"
  else
    mkdir -p "$(dirname "$DEST/$rel")"
    cp -R "$SRC/$rel" "$DEST/$rel"
    echo "added  $rel"
  fi
}

# Skills: add each one that the project doesn't have yet
mkdir -p "$DEST/.agents/skills"
for dir in "$SRC"/.agents/skills/*/; do
  copy_if_missing ".agents/skills/$(basename "$dir")"
done

for f in AGENTS.md CLAUDE.md .mcp.json .cursor/mcp.json .vscode/mcp.json \
         .gemini/settings.json mcp/codex.toml .env.example docs/TOOLS.md; do
  copy_if_missing "$f"
done
mkdir -p "$DEST/docs/decisions" "$DEST/docs/wiki"

# Claude Code reads .claude/skills: point it at the shared folder
if [ ! -e "$DEST/.claude/skills" ]; then
  mkdir -p "$DEST/.claude"
  ln -s ../.agents/skills "$DEST/.claude/skills"
  echo "linked .claude/skills -> .agents/skills"
fi

# Make sure secrets stay out of git
touch "$DEST/.gitignore"
for line in ".env" "graphify-out/" "strix_runs/"; do
  grep -qxF "$line" "$DEST/.gitignore" || echo "$line" >> "$DEST/.gitignore"
done

echo
echo "Done. Next: fill in section 5 of AGENTS.md, copy .env.example to .env,"
echo "and see docs/TOOLS.md for the one-time tool setup."
