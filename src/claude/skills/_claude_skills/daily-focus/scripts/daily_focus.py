#!/usr/bin/env python3
"""Keep a light log of ideas and time boxes, in a data folder that never enters Git.

The data folder is ``DAILY_FOCUS_DIR``, or ``_daily_focus/`` in the Claude config directory (``CLAUDE_CONFIG_DIR``, or
``~/.claude`` when unset).

Usage::

    python3 scripts/daily_focus.py setup
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

CONFIG_TEMPLATE = """\
# Settings for /daily-focus brief, which not every version of the skill has yet. Lines starting with # are notes.

[paths]
# the to-do list the brief reads
todo_file = {todo_file}
# folders that hold your Git repos, one per indented line under repo_folders, such as:
#     ~/git
repo_folders =

[brief]
# the day the brief raises an old idea
idea_day = Monday
# how far over its budget a time box runs before the brief says so
overrun_percent = 50
# how long an item stays in the Top 3 before the brief questions it
top_3_days = 10
# how old an idea is before the brief raises it
old_idea_days = 30
"""
IDEAS_TEMPLATE = """\
# Ideas

| Added | Size | Idea |
|---|---|---|
"""
TIMEBOX_TEMPLATE = """\
# Time Box Log

| Start | Budget (min) | End | Task |
|---|---|---|---|
"""


def config_dir() -> Path:
    """Return the Claude config directory."""
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser().resolve()


def data_dir() -> Path:
    """Return the folder that holds the config and logs, whether or not it exists yet."""
    return Path(os.environ.get("DAILY_FOCUS_DIR") or config_dir() / "_daily_focus").expanduser()


def enclosing_repo(folder: Path) -> Path | None:
    """Return the Git repo a folder is in, or None."""
    # .git is a folder in a repo, and a file in a worktree
    return next((path for path in (folder, *folder.parents) if (path / ".git").exists()), None)


def folder_problem(folder: Path) -> str | None:
    """Return why a folder can't hold the data, or None if it can."""
    if not folder.is_absolute():
        return f"{folder} is a relative path, so it would change with the current folder."
    if folder.exists() and not folder.is_dir():
        return f"{folder} is a file, not a folder."
    repo = enclosing_repo(folder.resolve())
    if repo:
        return f"{folder} is inside the Git repo {repo}, so your notes could be committed."
    return None


def setup() -> int:
    """Create any missing config and data files, returning 1 without writing when the folder can't hold them."""
    folder = data_dir()
    problem = folder_problem(folder)
    if problem:
        advice = "Set DAILY_FOCUS_DIR to the full path of a folder outside any repo; nothing was created."
        print(f"{problem} {advice}", file=sys.stderr)
        return 1
    folder.mkdir(parents=True, exist_ok=True)
    files = {
        "config.ini": CONFIG_TEMPLATE.format(todo_file=config_dir() / "TODO.md"),
        "ideas.md": IDEAS_TEMPLATE,
        "timebox_log.md": TIMEBOX_TEMPLATE,
    }
    for name, text in files.items():
        path = folder / name
        if path.exists():
            print(f"Kept {path}")
        else:
            path.write_text(text, encoding="utf-8")
            print(f"Created {path}")
    return 0


def main(argv: list[str] | None = None) -> int:
    """Run the action named on the command line."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("setup", help="create any missing config and data files")
    parser.parse_args(argv)
    return setup()


if __name__ == "__main__":
    raise SystemExit(main())
