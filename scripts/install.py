#!/usr/bin/env python3
"""Link the skills in this checkout into the user's skills directory."""

import os
from pathlib import Path
import sys


def main():
    source = Path(__file__).resolve().parent.parent / "skills"
    destination = Path(os.environ.get("SKILLS_DIR", "~/.agents/skills")).expanduser()
    skills = sorted(path for path in source.iterdir() if path.is_dir())
    errors = []
    pending = []

    for skill in skills:
        target = destination / skill.name
        if not (skill / "SKILL.md").is_file():
            errors.append(f"Missing SKILL.md: {skill}")
        elif target.is_symlink() and target.resolve() == skill.resolve():
            print(f"Already installed: {skill.name}")
        elif target.exists() or target.is_symlink():
            errors.append(f"Destination already exists: {target}")
        else:
            pending.append((skill, target))

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    destination.mkdir(parents=True, exist_ok=True)
    for skill, target in pending:
        target.symlink_to(skill.resolve(), target_is_directory=True)
        print(f"Installed: {skill.name} -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
