"""Setup steps Copier runs after copying the template (see _tasks in copier.yml).

Plain Python instead of shell commands, because Copier runs tasks with cmd.exe
on Windows. Copier runs this with its own interpreter, from the project folder:

    python after_copy.py profile <path>    create the learner profile once
    python after_copy.py blueprint         install AI Blueprint, keep our rules
"""

import shutil
import subprocess
import sys
from pathlib import Path

PROFILE_SEED = Path(".agents/skills/adaptive-teaching/profile.seed.md")
BLUEPRINT = "create-ai-blueprint@1.17.0"


def create_profile(path: str) -> None:
    profile = Path(path).expanduser()
    if profile.exists():
        return
    profile.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PROFILE_SEED, profile)
    print(f"Created your learner profile: {profile}")


def install_blueprint() -> None:
    """AI Blueprint writes its own AGENTS.md; smart-dev's rules go below it."""
    agents, ours = Path("AGENTS.md"), Path(".smart-dev-agents.md")
    agents.replace(ours)
    npx = shutil.which("npx")  # finds npx.cmd on Windows
    command = [npx or "npx", "-y", BLUEPRINT, "--", "--claude", "--codex", "--yes"]
    installed = npx is not None and subprocess.run(command, check=False).returncode == 0
    if installed and agents.exists():
        rules = ours.read_text(encoding="utf-8")
        theirs = agents.read_text(encoding="utf-8")
        with agents.open("w", encoding="utf-8", newline="\n") as f:
            f.write(f"{theirs}\n---\n\n{rules}")
        ours.unlink()
        return
    ours.replace(agents)
    print(f"AI Blueprint install failed: run it later with npx {BLUEPRINT}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "profile":
        create_profile(args[1])
    elif args == ["blueprint"]:
        install_blueprint()
    else:
        sys.exit(__doc__)
