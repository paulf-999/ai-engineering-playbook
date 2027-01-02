"""List saved plans by status, file them by status and month, and archive old drafts.

Saved plans live in <Claude config>/_plans/<status folder>/YYYY/MM/, one folder each. The status comes from the plan's
status line, and the month from the date its folder name starts with; a plan with no date sits straight in its status
folder.
Plan mode's own scratch plans live in <Claude config>/plans/, and drafts in <Claude config>/_drafts/, where
<Claude config> is $CLAUDE_CONFIG_DIR, or ~/.claude when unset. No file is deleted or overwritten: anything that can't
be moved safely is reported and left in place. With --yes, as make install runs it, clean also creates any missing
status folder.

Usage: claude_manage_plans.py list | clean [--yes]
"""

import argparse
import os
import re
from datetime import date
from pathlib import Path

# Each status and its folder, numbered so the folders sort in the order a plan moves through them
STATUSES = {
    "Draft": "01_draft",
    "Active": "02_active",
    "Parked": "03_parked",
    "Done": "04_done",
    "Dropped": "05_dropped",
}
MAX_AGE_DAYS = 14
STATUS_LINE = re.compile(r"^\*\*Plan status:\*\*(.*)$", re.MULTILINE | re.IGNORECASE)
# The emoji before the status word is optional
STATUS_WORD = re.compile(rf"\s*(?:[^\w\s]+\s*)?({'|'.join(STATUSES)})\b")
# The date has its own line, or ends the status line in older plans
UPDATED = re.compile(
    r"^\*\*(?:Updated:\*\*|Plan status:\*\*.*\bupdated) (\d{4}-\d{2}-\d{2})\b", re.MULTILINE | re.IGNORECASE
)
DATED_NAME = re.compile(r"(\d{4})_(0[1-9]|1[0-2])_\d{2}_")
YEAR_OR_MONTH_FOLDER = re.compile(r"\d{4}(/\d{2})?")


def config_dir():
    """Return the Claude config directory."""
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")


def saved_plans_dir():
    """Return the folder that holds saved plans."""
    return config_dir() / "_plans"


def scratch_plans_dir():
    """Return the folder plan mode writes its scratch plans to."""
    return config_dir() / "plans"


def drafts_dir():
    """Return the folder that holds drafts."""
    return config_dir() / "_drafts"


def drafts():
    """Return each draft file not yet archived, leaving out symlinks and Finder's .DS_Store files."""
    root = drafts_dir()
    return sorted(
        path
        for path in root.rglob("*")
        if path.is_file()
        and not path.is_symlink()
        and path.name != ".DS_Store"
        and root / "archived" not in path.parents
    )


def days_since_changed(path, today):
    """Return how many days ago a file last changed."""
    return (today - date.fromtimestamp(path.stat().st_mtime)).days


def status_folders():
    """Return the folder for each status."""
    return [saved_plans_dir() / folder for folder in STATUSES.values()]


def create_status_folders():
    """Create any missing status folder, so the full sequence shows before each has a plan."""
    for folder in status_folders():
        folder.mkdir(parents=True, exist_ok=True)


def saved_plans():
    """Return each saved plan's folder, whether in a status folder, one of its months or straight in _plans/."""
    loose = [plan.parent for plan in saved_plans_dir().glob("*/plan.md") if plan.parent not in status_folders()]
    filed = [
        path
        for folder in status_folders()
        for pattern in ("*", "[0-9][0-9][0-9][0-9]/*", "[0-9][0-9][0-9][0-9]/[0-9][0-9]/*")
        for path in folder.glob(pattern)
        if path.is_dir() and not YEAR_OR_MONTH_FOLDER.fullmatch(path.relative_to(folder).as_posix())
    ]
    return sorted(filed + loose)


def filed_path(plan, status):
    """Return where a plan belongs: its status folder, then the year and month if its name has a date."""
    dated = DATED_NAME.match(plan.name)
    return (saved_plans_dir() / STATUSES[status]).joinpath(*(dated.groups() if dated else ()), plan.name)


def read_plan(folder, today):
    """Return a plan's status, or None when missing or unrecognised, and the days since it was updated."""
    plan = folder / "plan.md"
    if not plan.is_file():
        return None, 0
    text = plan.read_text(encoding="utf-8", errors="replace")
    line = STATUS_LINE.search(text)
    status = STATUS_WORD.match(line.group(1) if line else "")
    updated = UPDATED.search(text)
    try:
        days = (today - date.fromisoformat(updated.group(1))).days if updated else days_since_changed(plan, today)
    except ValueError:
        days = days_since_changed(plan, today)
    return status and status.group(1), days


def label(path):
    """Return a plan or draft's path relative to the folder that holds its kind."""
    for root in (saved_plans_dir(), scratch_plans_dir(), drafts_dir()):
        if root in path.parents:
            return f"{root.name}/{path.relative_to(root)}"
    return str(path)


def single_file_moves():
    """Return the moves that put older plans, each a single file, in their month under the status folder they're in."""
    statuses = {folder: status for status, folder in STATUSES.items()}
    files = sorted(path for folder in status_folders() for path in folder.glob("*.md") if path.is_file())
    moves = [(path, filed_path(path, statuses[path.parent.name])) for path in files]
    return [(source, target) for source, target in moves if source != target]


def find_moves(today):
    """Return the (source, target) moves to make, and a line for each plan or draft to leave in place."""
    wanted, left = [], []
    for folder in saved_plans():
        status, _ = read_plan(folder, today)
        if status is None:
            left.append(f"{label(folder)}: missing or unrecognised status")
        elif folder != filed_path(folder, status):
            wanted.append((folder, filed_path(folder, status)))
    wanted.extend(single_file_moves())
    for path in sorted(scratch_plans_dir().glob("*.md")):
        if path.is_file() and days_since_changed(path, today) >= MAX_AGE_DAYS:
            wanted.append((path, scratch_plans_dir() / "archive" / path.name))
    for path in drafts():
        if days_since_changed(path, today) >= MAX_AGE_DAYS:
            wanted.append((path, drafts_dir() / "archived" / path.relative_to(drafts_dir())))
    moves = []
    for source, target in wanted:
        if os.path.lexists(target) or target in [taken for _, taken in moves]:
            left.append(f"{label(source)}: {label(target)} already exists")
        else:
            moves.append((source, target))
    return moves, left


def list_plans(today):
    """Print saved plans grouped by status, flagging those misfiled or stale."""
    groups = {status: [] for status in STATUSES}
    unknown = []
    for folder in saved_plans():
        status, days = read_plan(folder, today)
        if status is None:
            unknown.append(label(folder))
            continue
        flags = []
        if folder != filed_path(folder, status):
            flags.append(f"misfiled in {folder.parent.relative_to(config_dir())}/")
        if status in ("Draft", "Active") and days >= MAX_AGE_DAYS:
            flags.append(f"not updated for {days} days")
        groups[status].append(f"{folder.name}{' — ' if flags else ''}{', '.join(flags)}")
    groups["Missing or unrecognised status"] = unknown
    printed = [f"{name} ({len(plans)})\n" + "\n".join(f"  {plan}" for plan in plans) for name, plans in groups.items()]
    print("\n".join(text for text, plans in zip(printed, groups.values()) if plans) or "No saved plans.")


def remove_emptied_folders(folder):
    """Remove a drafts, year or month folder that a move left empty, and each parent it empties in turn."""
    roots = [drafts_dir(), *status_folders()]
    while any(root in folder.parents for root in roots) and not any(folder.iterdir()):
        folder.rmdir()
        folder = folder.parent


def clean_plans(today, assume_yes):
    """File saved plans and archive old scratch plans and drafts, listing the moves and asking unless assume_yes."""
    moves, left = find_moves(today)
    for line in left:
        print(f"Left in place: {line}")
    if not moves:
        print("Nothing to move.")
        return
    if not assume_yes:
        for source, target in moves:
            print(f"{label(source)} -> {label(target.parent)}/")
        try:
            answer = input(f"Move these {len(moves)}? [y/N] ")
        except EOFError:
            answer = ""
        if answer.strip().lower() != "y":
            print("Nothing moved.")
            return
    moved = 0
    for source, target in moves:
        # Checked again, since the target may have appeared while the question was open
        if os.path.lexists(target):
            print(f"Left in place: {label(source)}: {label(target)} already exists")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        source.rename(target)
        remove_emptied_folders(source.parent)
        moved += 1
    print(f"Moved {moved} item(s) into their status or archive folder.")


def main(argv=None, today=None):
    """Run the command named on the command line."""
    parser = argparse.ArgumentParser(description="List or file saved plans, and archive old drafts.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="list saved plans by status")
    clean = commands.add_parser("clean", help="file saved plans and archive old scratch plans and drafts")
    clean.add_argument("--yes", action="store_true", help="move without asking")
    args = parser.parse_args(argv)
    today = today or date.today()
    if args.command == "list":
        list_plans(today)
    else:
        if args.yes:
            create_status_folders()
        clean_plans(today, args.yes)


if __name__ == "__main__":
    main()
