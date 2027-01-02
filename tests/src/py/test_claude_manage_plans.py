"""Tests for the plan manager: listing saved plans by status, and filing plans and drafts without overwriting any."""

import importlib
import os
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import pytest
from _paths import REPO_ROOT

sys.path.insert(0, str(REPO_ROOT / "src" / "py"))
manage_plans = importlib.import_module("claude_manage_plans")

TODAY = date(2026, 11, 24)
STATUS_FOLDERS = [
    ("📝 Draft", "01_draft"),
    ("🟢 Active", "02_active"),
    ("⏸️ Parked", "03_parked"),
    ("✅ Done", "04_done"),
    ("🗑️ Dropped", "05_dropped"),
]


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    """Point the home and Claude config folders at tmp_path, so no test touches the real ones."""
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    return tmp_path


def make_plan(home, folder, name, status_line):
    """Save a plan folder, with a spec beside its plan, and return the folder's path."""
    plan = home / "config/_plans" / folder / name
    plan.mkdir(parents=True)
    (plan / "plan.md").write_text(f"# Plan\n\n{status_line}\n", encoding="utf-8")
    (plan / "spec.md").write_text(name)
    return plan


def status_line(status, updated=TODAY):
    """Return a plan's status line."""
    return f"**Plan Status:** {status}\\\n**Updated:** {updated}"


def make_scratch(config, name, age_days, folder="plans"):
    """Write a scratch plan, or a file in another config folder, last changed age_days ago and return its path."""
    path = config / folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(name)
    changed = datetime(TODAY.year, TODAY.month, TODAY.day, 12) - timedelta(days=age_days)
    os.utime(path, (changed.timestamp(), changed.timestamp()))
    return path


def run(*args):
    """Run the script's main with a fixed date."""
    manage_plans.main(list(args), today=TODAY)


@pytest.mark.parametrize(("status", "folder"), STATUS_FOLDERS)
def test_clean_files_the_whole_folder_by_status(home, status, folder):
    """A plan in another folder moves, with all its files, to the one its status names."""
    start = "03_parked" if folder == "02_active" else "02_active"
    old = make_plan(home, start, "x", status_line(status))
    run("clean", "--yes")
    new = home / "config/_plans" / folder / "x"
    assert not old.exists()
    assert (new / "plan.md").exists() and (new / "spec.md").read_text() == "x"


def test_clean_files_a_plan_outside_every_status_folder(home):
    """A plan saved straight into _plans/ is filed too."""
    make_plan(home, ".", "x", status_line("✅ Done"))
    run("clean", "--yes")
    assert (home / "config/_plans/04_done/x/plan.md").exists()


@pytest.mark.parametrize("start", [".", "04_done", "02_active", "02_active/2026/11", "04_done/2026/10", "04_done/2026"])
def test_clean_files_a_dated_plan_by_its_names_month(home, start):
    """A dated plan moves from anywhere in _plans/ to its status folder's year and month, taken from its name."""
    name = "2026_11_02_x"
    make_plan(home, start, name, status_line("✅ Done", date(2026, 12, 1)))
    run("clean", "--yes")
    plans = home / "config/_plans"
    assert [path.parent for path in plans.rglob("plan.md")] == [plans / "04_done/2026/11" / name]
    assert (plans / "04_done/2026/11" / name / "spec.md").read_text() == name


@pytest.mark.parametrize("name", ["x", "2026_11_x", "2026_13_01_x"])
def test_plan_without_a_date_stays_in_its_status_folder(home, capsys, name):
    """A plan whose name doesn't open with a date isn't put in a month."""
    plan = make_plan(home, "04_done", name, status_line("✅ Done"))
    run("clean", "--yes")
    assert "Nothing to move" in capsys.readouterr().out
    assert plan.exists()


def test_clean_files_a_dated_single_file_plan_by_month(home):
    """A plan kept as one file moves to its month under the same status, while an undated file stays."""
    done = home / "config/_plans/04_done"
    done.mkdir(parents=True)
    for name in ["2026_10_06_x.md", "x.md"]:
        (done / name).write_text(name)
    run("clean", "--yes")
    assert sorted(str(path.relative_to(done)) for path in done.rglob("*.md")) == ["2026/10/2026_10_06_x.md", "x.md"]


def test_filing_plans_removes_only_emptied_month_folders(home):
    """A month left empty goes, with its year, while a month still in use and the status folder stay."""
    make_plan(home, "02_active/2025/12", "2025_12_01_x", status_line("✅ Done"))
    make_plan(home, "02_active/2026/11", "2026_11_01_x", status_line("✅ Done"))
    kept = make_plan(home, "02_active/2026/11", "2026_11_02_x", status_line("🟢 Active"))
    make_plan(home, "03_parked/2026/11", "2026_11_03_x", status_line("✅ Done"))
    run("clean", "--yes")
    plans = home / "config/_plans"
    assert kept.exists()
    assert [path.name for path in (plans / "02_active").iterdir()] == ["2026"]
    assert list((plans / "03_parked").iterdir()) == []


@pytest.mark.parametrize("line", ["", "**Plan status:** 🟣 Waiting · updated 2026-11-24"])
def test_unknown_status_is_reported_and_left(home, capsys, line):
    """Both commands name a plan with a missing or unrecognised status, and clean leaves it."""
    plan = make_plan(home, "02_active", "x", line)
    run("list")
    assert "02_active/x" in capsys.readouterr().out
    run("clean", "--yes")
    assert "02_active/x" in capsys.readouterr().out
    assert plan.exists()


@pytest.mark.parametrize(("name", "target"), [("x", "04_done"), ("2026_11_02_x", "04_done/2026/11")])
def test_plan_name_clash_is_reported_and_left(home, capsys, name, target):
    """A plan whose name is taken in the target folder stays, and neither copy changes."""
    plan = make_plan(home, "02_active", name, status_line("✅ Done"))
    taken = make_plan(home, target, name, status_line("✅ Done"))
    (taken / "spec.md").write_text("original")
    run("clean", "--yes")
    assert f"02_active/{name}" in capsys.readouterr().out
    assert plan.exists() and (taken / "spec.md").read_text() == "original"


def test_two_plans_bound_for_one_name_do_not_merge(home):
    """When two folders would land on one name, only the first moves."""
    make_plan(home, "02_active", "x", status_line("✅ Done"))
    second = make_plan(home, "03_parked", "x", status_line("✅ Done"))
    run("clean", "--yes")
    assert second.exists()
    assert sorted(p.name for p in (home / "config/_plans/04_done/x").iterdir()) == ["plan.md", "spec.md"]


@pytest.mark.parametrize(("age", "archived"), [(13, False), (14, True)])
def test_scratch_plans_are_archived_at_14_days(home, age, archived):
    """A scratch plan is archived once unchanged for 14 days."""
    path = make_scratch(home / "config", "x.md", age)
    run("clean", "--yes")
    assert path.exists() is not archived
    assert (home / "config/plans/archive/x.md").exists() is archived


def test_only_top_level_markdown_scratch_plans_are_archived(home):
    """Other file types, and files in subfolders, stay put."""
    kept = [make_scratch(home / "config", name, 20) for name in ["notes.txt", "draft/x.md"]]
    run("clean", "--yes")
    assert all(path.exists() for path in kept)


@pytest.mark.parametrize(("age", "archived"), [(13, False), (14, True)])
@pytest.mark.parametrize("name", ["x.csv", "general/x.md", "general/notes/x.md"])
def test_drafts_are_archived_at_14_days(home, name, age, archived):
    """A draft of any type is archived under its own subfolder once unchanged for 14 days."""
    path = make_scratch(home / "config", name, age, "_drafts")
    run("clean", "--yes")
    assert path.exists() is not archived
    assert (home / "config/_drafts/archived" / name).exists() is archived


def test_archiving_drafts_removes_only_emptied_folders(home):
    """A folder left empty goes, while one that still holds a recent draft stays, and so does _drafts/ itself."""
    make_scratch(home / "config", "pr/deep/x.md", 14, "_drafts")
    make_scratch(home / "config", "general/old.md", 14, "_drafts")
    recent = make_scratch(home / "config", "general/new.md", 1, "_drafts")
    run("clean", "--yes")
    drafts = home / "config/_drafts"
    assert recent.exists()
    assert sorted(path.name for path in drafts.iterdir()) == ["archived", "general"]


def test_archived_drafts_ds_store_and_symlinks_stay(home, capsys):
    """Drafts archived already, Finder's .DS_Store files and symlinks aren't moved."""
    kept = [make_scratch(home / "config", name, 20, "_drafts") for name in ["archived/general/x.md", ".DS_Store"]]
    target = make_scratch(home / "config", "x.md", 20, "elsewhere")
    link = home / "config/_drafts/link.md"
    link.symlink_to(target)
    run("clean", "--yes")
    assert "Nothing to move" in capsys.readouterr().out
    assert all(path.exists() for path in [*kept, target]) and link.is_symlink()


def test_draft_name_clash_is_reported_and_left(home, capsys):
    """A draft whose name is archived already stays, and the archived copy is unchanged."""
    path = make_scratch(home / "config", "general/x.md", 20, "_drafts")
    archived = home / "config/_drafts/archived/general/x.md"
    archived.parent.mkdir(parents=True)
    archived.write_text("original")
    run("clean", "--yes")
    assert "_drafts/general/x.md" in capsys.readouterr().out
    assert path.exists() and archived.read_text() == "original"


def test_config_folder_defaults_to_dot_claude(home, monkeypatch):
    """With CLAUDE_CONFIG_DIR unset, saved and scratch plans are read from ~/.claude."""
    monkeypatch.delenv("CLAUDE_CONFIG_DIR")
    make_scratch(home / ".claude", "x.md", 14)
    plan = home / ".claude/_plans/02_active/x/plan.md"
    plan.parent.mkdir(parents=True)
    plan.write_text(status_line("✅ Done"), encoding="utf-8")
    run("clean", "--yes")
    assert (home / ".claude/plans/archive/x.md").exists()
    assert (home / ".claude/_plans/04_done/x/plan.md").exists()


@pytest.mark.parametrize(("answer", "moved"), [("y", True), ("n", False), ("", False)])
def test_clean_previews_then_asks(home, monkeypatch, capsys, answer, moved):
    """Without --yes, clean shows the moves first and makes them only on a y."""
    plan = make_plan(home, "02_active", "x", status_line("✅ Done"))
    seen = []
    monkeypatch.setattr("builtins.input", lambda _prompt: seen.append(capsys.readouterr().out) or answer)
    run("clean")
    assert "02_active/x" in seen[0] and "04_done" in seen[0]
    assert plan.exists() is not moved


def test_clean_without_input_moves_nothing(home, monkeypatch):
    """A closed stdin counts as a no."""
    plan = make_plan(home, "02_active", "x", status_line("✅ Done"))

    def closed(_prompt):
        raise EOFError

    monkeypatch.setattr("builtins.input", closed)
    run("clean")
    assert plan.exists()


def test_second_clean_finds_nothing_and_asks_nothing(home, monkeypatch, capsys):
    """Once filed, a plan isn't moved again."""
    make_plan(home, "02_active", "x", status_line("✅ Done"))
    run("clean", "--yes")
    capsys.readouterr()
    monkeypatch.setattr("builtins.input", lambda _prompt: pytest.fail("asked with nothing to move"))
    run("clean")
    assert "Nothing to move" in capsys.readouterr().out


def test_list_groups_by_status_and_moves_nothing(home, capsys):
    """Each plan is listed under its status with the group's count, and a misfiled one is flagged."""
    for status, folder in STATUS_FOLDERS:
        make_plan(home, folder, f"{folder}_plan", status_line(status))
    misfiled = make_plan(home, "02_active", "finished", status_line("✅ Done"))
    run("list")
    out = capsys.readouterr().out
    headings = ["Draft (1)", "Active (1)", "Parked (1)", "Done (2)", "Dropped (1)"]
    positions = [out.index(heading) for heading in headings]
    assert positions == sorted(positions)
    assert out.index("Done (2)") < out.index("finished") < out.index("Dropped (1)")
    assert "misfiled in _plans/02_active/" in out
    assert out.count("misfiled") == 1
    assert misfiled.exists()


def test_list_finds_plans_in_month_folders(home, capsys):
    """A plan in its month is listed unflagged, and one outside its month is flagged with where it is."""
    make_plan(home, "04_done/2026/11", "2026_11_02_x", status_line("✅ Done"))
    make_plan(home, "04_done/2026/10", "2026_11_03_x", status_line("✅ Done"))
    run("list")
    assert capsys.readouterr().out == "Done (2)\n  2026_11_03_x — misfiled in _plans/04_done/2026/10/\n  2026_11_02_x\n"


@pytest.mark.parametrize(
    ("status", "age", "flagged"),
    [("📝 Draft", 14, True), ("🟢 Active", 13, False), ("🟢 Active", 14, True), ("⏸️ Parked", 30, False)],
)
def test_list_flags_draft_and_active_plans_not_updated_for_14_days(home, capsys, status, age, flagged):
    """Only a Draft or Active plan whose status line is 14 or more days old is flagged."""
    folder = dict(STATUS_FOLDERS)[status]
    make_plan(home, folder, "x", status_line(status, TODAY - timedelta(days=age)))
    run("list")
    assert (f"not updated for {age} days" in capsys.readouterr().out) is flagged


def test_list_reads_the_date_on_an_older_plans_status_line(home, capsys):
    """An older plan, whose status line ends with its date, is still flagged as stale."""
    make_plan(home, "02_active", "x", f"**Plan Status:** 🟢 Active · updated {TODAY - timedelta(days=14)}")
    run("list")
    assert "not updated for 14 days" in capsys.readouterr().out


def test_list_dates_a_plan_without_a_date_by_its_file(home, capsys):
    """An Active plan with no updated date falls back to when its plan.md last changed."""
    plan = make_plan(home, "02_active", "x", "**Plan status:** 🟢 Active")
    changed = datetime(TODAY.year, TODAY.month, TODAY.day, 12) - timedelta(days=14)
    os.utime(plan / "plan.md", (changed.timestamp(), changed.timestamp()))
    run("list")
    assert "not updated for 14 days" in capsys.readouterr().out


def test_list_with_no_plan_folders_is_not_an_error(home):
    """A machine with no plans yet gets no error and no new folders."""
    run("list")
    assert list(Path(home).iterdir()) == []


def test_clean_with_yes_creates_every_status_folder(home):
    """The installer's run creates each status folder, even on a machine with no plans yet."""
    run("clean", "--yes")
    folders = sorted(path.name for path in (home / "config/_plans").iterdir())
    assert folders == [folder for _, folder in STATUS_FOLDERS]


def test_clean_with_yes_prints_only_the_count(home, capsys):
    """With --yes there's nothing to approve, so clean gives one line however many plans it moves."""
    make_plan(home, "02_active", "finished", status_line("✅ Done"))
    for name in ("a.md", "b.md"):
        make_scratch(home / "config", name, 14)
    run("clean", "--yes")
    assert capsys.readouterr().out == "Moved 3 item(s) into their status or archive folder.\n"
