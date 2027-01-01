#!/usr/bin/env python3
"""Keep a light log of ideas and time boxes, in a data folder that never enters Git.

The data folder is ``DAILY_FOCUS_DIR``, or ``_daily_focus/`` in the Claude config directory (``CLAUDE_CONFIG_DIR``, or
``~/.claude`` when unset).

Usage::

    python3 scripts/daily_focus.py setup
    python3 scripts/daily_focus.py idea {quick,deep} <<< "the idea"
    python3 scripts/daily_focus.py timebox <minutes> <<< "the task"
    python3 scripts/daily_focus.py timebox done

Text comes from stdin, so quotes and symbols in it never reach a shell.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

# datetime.UTC, which the linter prefers, needs Python 3.11, and the skill supports 3.10
UTC = timezone.utc  # noqa: UP017
STAMP = "%Y-%m-%dT%H:%M:%SZ"

CONFIG_TEMPLATE = """\
# Settings for /daily-focus brief. If your version has no brief action, nothing reads this file.
# Lines starting with # are notes.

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
    # the nearest path that exists is the folder itself, or where it would be created
    nearest = next(path for path in (folder, *folder.parents) if path.exists())
    if not nearest.is_dir():
        return f"{nearest} is a file, not a folder."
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


def table_cell(text: str) -> str:
    """Make text safe for one markdown table cell, escaping pipes and collapsing whitespace."""
    return " ".join(text.replace("|", "\\|").split())


def append_row(path: Path, *cells: str) -> None:
    """Add a row to the end of a file's table, even if its last line has no line ending."""
    text = path.read_text(encoding="utf-8").rstrip("\n")
    path.write_text(f"{text}\n| {' | '.join(cells)} |\n", encoding="utf-8")


def add_idea(path: Path, size: str, idea: str) -> str:
    """Log an idea with today's local date, and return what to tell the user."""
    append_row(path, date.today().isoformat(), size, idea)
    return f"Logged a {size} idea: {idea}"


def start_timebox(path: Path, minutes: int, task: str) -> str:
    """Log the start of a time box, and return what to tell the user."""
    append_row(path, datetime.now(UTC).strftime(STAMP), str(minutes), "", task)
    return f"Started a {minutes}-minute time box: {task}"


def close_timebox(path: Path) -> str | None:
    """Fill in the end of the latest open time box, and return its time taken, or None if none is open."""
    lines = path.read_text(encoding="utf-8").splitlines()
    for index in range(len(lines) - 1, -1, -1):
        # split on the pipes between cells, not the escaped ones inside them
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", lines[index])[1:-1]]
        if len(cells) != 4 or cells[2]:
            continue
        try:
            start, budget = datetime.strptime(cells[0], STAMP).replace(tzinfo=UTC), int(cells[1])
        except ValueError:
            # a heading, or a row edited by hand into another format
            continue
        end = datetime.now(UTC)
        lines[index] = f"| {cells[0]} | {budget} | {end.strftime(STAMP)} | {cells[3]} |"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        taken = int((end - start).total_seconds() // 60)
        over = f"{taken - budget} over" if taken > budget else "within"
        return f"Closed after {taken} min, {over} its {budget}-minute budget: {cells[3]}"
    return None


def log(args: argparse.Namespace) -> int:
    """Run a logging action, returning 1 without writing when it can't be logged."""
    folder = data_dir()
    path = folder / ("ideas.md" if args.action == "idea" else "timebox_log.md")
    problem = folder_problem(folder) or (None if path.exists() else f"{path} doesn't exist. Run /daily-focus setup.")
    closing = args.action == "timebox" and args.minutes == "done"
    text = "" if problem or closing else table_cell(sys.stdin.read())
    if not (problem or closing or text):
        problem = "There's no text to log."
    if problem:
        print(problem, file=sys.stderr)
        return 1
    if closing:
        message = close_timebox(path) or "No time box is open."
    elif args.action == "idea":
        message = add_idea(path, args.size, text)
    else:
        message = start_timebox(path, args.minutes, text)
    print(message)
    return 0


def minutes_or_done(value: str) -> int | str:
    """Read a time box's argument: "done", or a whole number of minutes above 0."""
    if value == "done":
        return value
    if not re.fullmatch(r"[0-9]+", value) or int(value) == 0:
        raise argparse.ArgumentTypeError(f"{value!r} isn't a whole number of minutes, or done")
    return int(value)


def main(argv: list[str] | None = None) -> int:
    """Run the action named on the command line."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("setup", help="create any missing config and data files")
    idea = actions.add_parser("idea", help="log the idea on stdin")
    idea.add_argument("size", choices=["quick", "deep"])
    timebox = actions.add_parser("timebox", help="start a time box for the task on stdin, or close the latest")
    timebox.add_argument("minutes", type=minutes_or_done, help="the budget in minutes, or done")
    args = parser.parse_args(argv)
    return setup() if args.action == "setup" else log(args)


if __name__ == "__main__":
    raise SystemExit(main())
