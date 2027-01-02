#!/usr/bin/env python3
"""Log ideas and time boxes, in a data folder that never enters Git, and gather the facts for a daily brief.

The data folder is ``DAILY_FOCUS_DIR``, or ``_skill_data/claude_daily_focus/`` in the Claude config directory
(``CLAUDE_CONFIG_DIR``, or ``~/.claude`` when unset).

Usage::

    python3 scripts/daily_focus.py setup
    python3 scripts/daily_focus.py idea {quick,deep} <<< "the idea"
    python3 scripts/daily_focus.py timebox <minutes> <<< "the task"
    python3 scripts/daily_focus.py timebox done
    python3 scripts/daily_focus.py brief

Text comes from stdin, so quotes and symbols in it never reach a shell.
"""

from __future__ import annotations

import argparse
import calendar
import configparser
import os
import re
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import NamedTuple

# datetime.UTC, which the linter prefers, needs Python 3.11, and the skill supports 3.10
UTC = timezone.utc  # noqa: UP017
STAMP = "%Y-%m-%dT%H:%M:%SZ"
# how far back the brief looks for commits, and how many folders down it looks for repos
COMMIT_DAYS = 30
REPO_DEPTH = 3


class TimeBox(NamedTuple):
    """A row of the time box log, whose end is None while it's open."""

    start: datetime
    budget: int
    end: datetime | None
    task: str

    @property
    def over(self) -> int:
        """Return the whole minutes a closed time box ran over its budget, below 0 if it ended early."""
        return self.taken - self.budget

    @property
    def taken(self) -> int:
        """Return the whole minutes a closed time box took."""
        return int((self.end - self.start).total_seconds() // 60)

    def describe(self) -> str:
        """Return how long it took against its budget, or that it's still open."""
        if not self.end:
            return "not closed"
        return f"{self.taken} min, {f'{self.over} over' if self.over > 0 else 'within'} its {self.budget}-minute budget"


CONFIG_TEMPLATE = """\
# Settings for /claude-daily-focus brief.
# Lines starting with # are notes.

[paths]
# the to-do list the brief reads
todo_file = {todo_file}
# folders that hold your Git repos, one per indented line under repo_folders, such as:
#     ~/git
repo_folders =
# other names or emails on your commits, one per indented line, such as your GitHub username, used on merges
git_authors =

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
    return Path(os.environ.get("DAILY_FOCUS_DIR") or config_dir() / "_skill_data" / "claude_daily_focus").expanduser()


def default_todo_file() -> Path:
    """Return where the TODO list preference keeps the list, which DAILY_FOCUS_DIR doesn't change."""
    return config_dir() / "_skill_data" / "claude_daily_focus" / "TODO.md"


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
        "config.ini": CONFIG_TEMPLATE.format(todo_file=default_todo_file()),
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


def split_row(line: str) -> list[str]:
    """Return a markdown table row's cells, splitting on the pipes between them, not the escaped ones inside them."""
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]


def read_stamp(text: str) -> datetime:
    """Return a time from the time box log, or raise ValueError for another format."""
    return datetime.strptime(text, STAMP).replace(tzinfo=UTC)


def read_timebox(line: str) -> TimeBox | None:
    """Return a log row's time box, or None for a heading or a row edited into another format."""
    try:
        start, budget, end, task = split_row(line)
        return TimeBox(read_stamp(start), int(budget), read_stamp(end) if end else None, task)
    except ValueError:
        return None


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
        timebox = read_timebox(lines[index])
        if not timebox or timebox.end:
            continue
        closed = timebox._replace(end=datetime.now(UTC))
        cells = closed.start.strftime(STAMP), closed.budget, closed.end.strftime(STAMP), closed.task
        lines[index] = f"| {' | '.join(map(str, cells))} |"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return f"Closed after {closed.describe()}: {closed.task}"
    return None


def log(args: argparse.Namespace) -> int:
    """Run a logging action, returning 1 without writing when it can't be logged."""
    folder = data_dir()
    path = folder / ("ideas.md" if args.action == "idea" else "timebox_log.md")
    problem = folder_problem(folder) or (
        None if path.exists() else f"{path} doesn't exist. Run /claude-daily-focus setup."
    )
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


def load_config(path: Path) -> configparser.ConfigParser:
    """Return the settings, with the default for any the file lacks, or raise an error for one that can't be used."""
    config = configparser.ConfigParser(interpolation=None)
    config.read_string(CONFIG_TEMPLATE.format(todo_file=default_todo_file()))
    config.read(path, encoding="utf-8")
    # an older config.ini names the list's old place, which an install moves it from
    old_todo_file = config_dir() / "TODO.md"
    if config["paths"]["todo_file"] == str(old_todo_file) and not old_todo_file.exists():
        config["paths"]["todo_file"] = str(default_todo_file())
    if config["brief"]["idea_day"] not in calendar.day_name:
        raise ValueError(f"idea_day is {config['brief']['idea_day']!r}, not a day such as Monday")
    for name in ("overrun_percent", "top_3_days", "old_idea_days"):
        config["brief"].getint(name)
    return config


def read_lines(path: Path, problems: list[str]) -> list[str]:
    """Return a file's lines, or none and a note in problems when it's missing or can't be read."""
    try:
        return path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        problems.append(f"{path} is missing")
    except (OSError, UnicodeDecodeError):
        problems.append(f"{path} couldn't be read")
    return []


def find_repos(folder: Path, problems: list[str], depth: int = REPO_DEPTH) -> list[Path]:
    """Return the folder if it's a Git repo, or the repos below it, skipping hidden folders."""
    try:
        if (folder / ".git").exists():
            return [folder]
        if depth == 0:
            return []
        children = [child for child in sorted(folder.iterdir()) if child.is_dir() and not child.name.startswith(".")]
    except OSError:
        # such as a folder macOS protects, or one that's gone
        problems.append(f"{folder} couldn't be opened")
        return []
    return [repo for child in children for repo in find_repos(child, problems, depth - 1)]


def run_git(repo: Path, *arguments: str) -> subprocess.CompletedProcess:
    """Run a git command in a repo, and return its result."""
    return subprocess.run(
        ["git", "-C", str(repo), *arguments], capture_output=True, encoding="utf-8", errors="replace", check=False
    )


def read_commits(repo: Path, authors: list[str], problems: list[str]) -> set[tuple[str, str]]:
    """Return the local time, and the repo and subject, of each of the user's recent commits on any branch."""
    own = [run_git(repo, "config", key).stdout.strip() for key in ("user.name", "user.email")]
    names = {name.casefold() for name in [*own, *authors] if name}
    options = ["--branches", "--remotes", "--no-merges", "--no-show-signature", f"--since={COMMIT_DAYS}.days"]
    options += ["--date=format-local:%Y-%m-%d %H:%M", "--format=%an%x09%ae%x09%cd%x09%s"]
    result = run_git(repo, "log", *options)
    if result.returncode:
        problems.append(f"{repo}'s commits couldn't be read")
    rows = [line.split("\t", 3) for line in result.stdout.split("\n") if line]
    # whole names and emails, since git's own --author would count Samantha's commits as Sam's
    # a set, since a commit can be on a branch here and on GitHub
    return {
        (time, f"{repo.name}: {subject}")
        for name, email, time, subject in rows
        if names & {name.casefold(), email.casefold()}
    }


def gather_commits(paths: configparser.SectionProxy, problems: list[str]) -> set[tuple[str, str]]:
    """Return the user's recent commits across every repo in the folders the settings list."""
    folders = [Path(folder).expanduser() for folder in paths["repo_folders"].splitlines() if folder]
    if not folders:
        problems.append("repo_folders is empty in config.ini, so no commits were read")
    repos = [repo for folder in folders for repo in find_repos(folder, problems)]
    authors = paths["git_authors"].splitlines()
    return {commit for repo in repos for commit in read_commits(repo, authors, problems)}


def read_date(text: str | None) -> date | None:
    """Return a YYYY-MM-DD date, or None for anything else."""
    try:
        return date.fromisoformat(text or "")
    except ValueError:
        return None


def read_todo(lines: list[str]) -> tuple[list[tuple[str, date | None]], list[str]]:
    """Return the Top 3, each with the date it joined, and the pending items, each with its effort."""
    top_3, pending, section, columns = [], [], "", []
    for line in lines:
        if line.startswith("## "):
            section, columns = line, []
        elif "Top 3" in section and (item := re.match(r"\d+\.\s+(.+?)(?:\s+\(since (.+)\))?\s*$", line)):
            top_3.append((item[1], read_date(item[2])))
        elif "Pending" in section and line.startswith("|"):
            cells = split_row(line)
            if "Item" in cells:
                columns = cells
            elif (row := dict(zip(columns, cells))).get("#", "").isdigit() and row.get("Item"):
                pending.append(f"#{row['#']} {row['Item']} ({row.get('Effort') or 'no effort set'})")
    return top_3, pending


def read_ideas(lines: list[str]) -> list[tuple[date, str]]:
    """Return the date and text of each idea, skipping headings and rows edited into another format."""
    rows = [split_row(line) for line in lines]
    return [(added, row[2]) for row in rows if len(row) == 3 and (added := read_date(row[0]))]


def pick_extra(
    timeboxes: list[TimeBox],
    top_3: list[tuple[str, date | None]],
    ideas: list[tuple[date, str]],
    settings: configparser.SectionProxy,
    today: date,
) -> str:
    """Return the first that applies: a recent time box well over budget, an old Top 3 item, or the week's old idea."""
    for box in reversed(timeboxes):
        if box.end and box.over * 100 >= settings.getint("overrun_percent") * box.budget:
            return f"overrun, so suggest continuing or parking it: {box.task}, {box.describe()}"
    since, item = min(((since, item) for item, since in top_3 if since), default=(today, ""))
    if item and (today - since).days >= settings.getint("top_3_days"):
        return f"{(today - since).days} days in the Top 3, so suggest finishing, splitting or dropping it: {item}"
    added, idea = min(ideas, default=(today, ""))
    is_idea_day = calendar.day_name[today.weekday()] == settings["idea_day"]
    if is_idea_day and idea and (today - added).days >= settings.getint("old_idea_days"):
        return f"an idea from {added}, so suggest starting or binning it: {idea}"
    return "none"


def brief() -> int:
    """Print the facts Claude writes the daily brief from, changing nothing, or return 1 if the settings are invalid."""
    today, folder, problems = date.today(), data_dir(), []
    try:
        config = load_config(folder / "config.ini")
    except (configparser.Error, ValueError) as error:
        print(f"{folder / 'config.ini'} has a setting that can't be read: {error}", file=sys.stderr)
        return 1
    top_3, pending = read_todo(read_lines(Path(config["paths"]["todo_file"]).expanduser(), problems))
    ideas = read_ideas(read_lines(folder / "ideas.md", problems))
    timeboxes = [box for box in map(read_timebox, read_lines(folder / "timebox_log.md", problems)) if box]
    commits = gather_commits(config["paths"], problems)

    # ISO dates sort in date order, so they can be compared as text
    started = {box: box.start.astimezone().date().isoformat() for box in timeboxes}
    days = {time[:10] for time, _ in commits} | set(started.values())
    last_day = max((day for day in days if day < today.isoformat()), default="")
    recent = [box for box in timeboxes if last_day and started[box] >= last_day]
    sections = {
        "Last active day": [last_day or "none found"],
        "Commits that day, oldest first": [
            text for time, text in sorted(commits) if last_day and time[:10] == last_day
        ],
        "Time boxes since that day began": [f"{box.task}: {box.describe()}" for box in recent],
        "Top 3": [f"{item}, {f'since {since}' if since else 'no date'}" for item, since in top_3],
        "Pending to-dos": pending,
        "Extra line": [pick_extra(recent, top_3, ideas, config["brief"], today)],
        "Couldn't read": problems,
    }
    print(f"Today: {calendar.day_name[today.weekday()]} {today}")
    for heading, items in sections.items():
        print(f"\n{heading}:\n" + "\n".join(f"- {item}" for item in items or ["none"]))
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
    actions.add_parser("brief", help="print the facts for the daily brief, changing nothing")
    args = parser.parse_args(argv)
    if args.action == "setup":
        return setup()
    return brief() if args.action == "brief" else log(args)


if __name__ == "__main__":
    raise SystemExit(main())
