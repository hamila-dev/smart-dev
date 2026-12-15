"""Mirror .agents/skills into .claude/skills (Claude Code only reads the latter).

Run after adding, changing or removing a skill:  python scripts/link-skills.py
Uses one symlink per skill; on Windows without symlink rights it copies instead.
Edit skills in .agents/skills: copies made here are refreshed on every run.
Skills you added to .claude/skills yourself are never touched.
"""

import shutil
from pathlib import Path

MARKER = ".copied-by-link-skills"  # tells our copies apart from your own skills

root = Path(__file__).resolve().parent.parent
src, dst = root / ".agents" / "skills", root / ".claude" / "skills"
dst.mkdir(parents=True, exist_ok=True)

for old in dst.iterdir():  # drop links and copies of skills that no longer exist
    if old.is_symlink() and not old.resolve().exists():
        old.unlink()
        print(f"removed {old.name}")
    elif (old / MARKER).is_file() and not (src / old.name).is_dir():
        shutil.rmtree(old)
        print(f"removed {old.name}")

for skill in sorted(p for p in src.iterdir() if p.is_dir()):
    target = dst / skill.name
    link = Path("..", "..", ".agents", "skills", skill.name)
    if target.is_file() and target.read_bytes().strip() == link.as_posix().encode():
        target.unlink()  # a symlink git checked out as a small text file
    elif (target / MARKER).is_file():
        shutil.rmtree(target)  # our earlier copy: refresh it
    elif target.exists() or target.is_symlink():
        continue
    try:
        target.symlink_to(link, target_is_directory=True)
        print(f"linked {skill.name}")
    except OSError:
        shutil.copytree(skill, target)
        (target / MARKER).touch()
        print(f"copied {skill.name} (no symlink permission)")
