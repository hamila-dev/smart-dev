"""Mirror .agents/skills into .claude/skills (Claude Code only reads the latter).

Run after adding or removing a skill:  python scripts/link-skills.py
Uses one symlink per skill; on Windows without symlink rights it copies instead.
"""

import shutil
from pathlib import Path

root = Path(__file__).resolve().parent.parent
src, dst = root / ".agents" / "skills", root / ".claude" / "skills"
dst.mkdir(parents=True, exist_ok=True)

for old in dst.iterdir():  # drop links to skills that no longer exist
    if old.is_symlink() and not old.resolve().exists():
        old.unlink()
        print(f"removed {old.name}")

for skill in sorted(p for p in src.iterdir() if p.is_dir()):
    target = dst / skill.name
    if target.exists() or target.is_symlink():
        continue
    try:
        link = Path("..", "..", ".agents", "skills", skill.name)
        target.symlink_to(link, target_is_directory=True)
        print(f"linked {skill.name}")
    except OSError:
        shutil.copytree(skill, target)
        print(f"copied {skill.name} (no symlink permission)")
