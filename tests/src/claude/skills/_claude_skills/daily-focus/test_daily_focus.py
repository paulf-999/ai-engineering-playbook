"""daily-focus' script sets up its data folder once, stays out of Git repos, and logs ideas and time boxes."""

import configparser
import importlib.util
import io
from datetime import UTC, date, datetime, timedelta

import pytest
from _paths import REPO_ROOT

SCRIPT = REPO_ROOT / "src/claude/skills/_claude_skills/daily-focus/scripts/daily_focus.py"
spec = importlib.util.spec_from_file_location("daily_focus", SCRIPT)
daily_focus = importlib.util.module_from_spec(spec)
spec.loader.exec_module(daily_focus)


@pytest.fixture
def config_dir(tmp_path, monkeypatch):
    """An empty Claude config directory, with no data folder set."""
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path))
    monkeypatch.delenv("DAILY_FOCUS_DIR", raising=False)
    return tmp_path


def read_files(folder):
    """Return each file's text by name."""
    return {path.name: path.read_text(encoding="utf-8") for path in folder.iterdir()}


def test_setup_creates_the_config_and_logs(config_dir):
    """A first setup creates 3 files in the default folder, with a config that parses."""
    assert daily_focus.main(["setup"]) == 0
    folder = config_dir / "_daily_focus"
    assert set(read_files(folder)) == {"config.ini", "ideas.md", "timebox_log.md"}
    config = configparser.ConfigParser(interpolation=None)
    config.read(folder / "config.ini", encoding="utf-8")
    assert config["paths"]["todo_file"] == str(config_dir.resolve() / "TODO.md")
    assert config.getint("brief", "overrun_percent") == 50


def test_second_setup_changes_nothing_but_a_missing_file(config_dir, monkeypatch):
    """Setup keeps the user's edits, and recreates only a file that's gone."""
    folder = config_dir / "elsewhere"
    monkeypatch.setenv("DAILY_FOCUS_DIR", str(folder))
    daily_focus.main(["setup"])
    with (folder / "ideas.md").open("a", encoding="utf-8") as ideas:
        ideas.write("| 2027-01-01 | quick | Example idea |\n")
    before = read_files(folder)
    assert daily_focus.main(["setup"]) == 0
    assert read_files(folder) == before, "a second setup changed a file"
    (folder / "timebox_log.md").unlink()
    daily_focus.main(["setup"])
    assert read_files(folder) == before, "setup should recreate only the missing file"


@pytest.mark.parametrize("is_worktree", [False, True], ids=["repo", "worktree"])
def test_setup_refuses_a_folder_inside_a_git_repo(config_dir, monkeypatch, capsys, is_worktree):
    """A data folder anywhere under a repo or worktree is refused, and nothing is created."""
    repo = config_dir / "repo"
    repo.mkdir()
    if is_worktree:
        (repo / ".git").write_text("gitdir: elsewhere\n")
    else:
        (repo / ".git").mkdir()
    monkeypatch.setenv("DAILY_FOCUS_DIR", str(repo / "notes/focus"))
    assert daily_focus.main(["setup"]) == 1
    assert "inside the Git repo" in capsys.readouterr().err
    assert not (repo / "notes").exists(), "a refused setup created a folder"


@pytest.mark.parametrize(
    ("name", "reason"),
    [("notes", "relative path"), ("{root}/notes.txt", "is a file"), ("{root}/notes.txt/focus", "is a file")],
)
def test_setup_refuses_a_path_that_isnt_a_folder(config_dir, monkeypatch, capsys, name, reason):
    """A relative path, or one to a file, is refused with the reason, and nothing is created."""
    monkeypatch.chdir(config_dir)
    (config_dir / "notes.txt").write_text("mine\n")
    monkeypatch.setenv("DAILY_FOCUS_DIR", name.format(root=config_dir))
    assert daily_focus.main(["setup"]) == 1
    assert reason in capsys.readouterr().err
    assert read_files(config_dir) == {"notes.txt": "mine\n"}, "a refused setup changed something"


# --- logging tests ---


@pytest.fixture
def logs(config_dir, monkeypatch):
    """A data folder that's set up, and a function that runs an action with text on stdin and returns its exit code."""
    daily_focus.main(["setup"])

    def run(*arguments, text=""):
        monkeypatch.setattr("sys.stdin", io.StringIO(text))
        return daily_focus.main(list(arguments))

    return config_dir / "_daily_focus", run


def stamp(minutes_ago):
    """Return a time in the log's format."""
    return (datetime.now(UTC) - timedelta(minutes=minutes_ago)).strftime(daily_focus.STAMP)


def test_idea_adds_a_dated_row_with_its_text_unchanged(logs):
    """An idea's quotes and symbols are kept, its pipes escaped and its lines joined, in one new row."""
    folder, run = logs
    assert run("idea", "deep", text='a | pipe, $(whoami) and "quotes"\nover two lines\n') == 0
    last = (folder / "ideas.md").read_text(encoding="utf-8").splitlines()[-1]
    assert last == f'| {date.today()} | deep | a \\| pipe, $(whoami) and "quotes" over two lines |'


@pytest.mark.parametrize(
    ("minutes_ago", "message"),
    [
        (85, "Closed after 85 min, 25 over its 60-minute budget"),
        (60, "Closed after 60 min, within its 60-minute budget"),
    ],
    ids=["over", "at_budget"],
)
def test_done_closes_the_latest_open_time_box(logs, capsys, minutes_ago, message):
    """Closing fills in the end of the latest open row only, and reports the time taken against its budget."""
    folder, run = logs
    path = folder / "timebox_log.md"
    older, latest = f"| {stamp(200)} | 30 |  | older |", f"| {stamp(minutes_ago)} | 60 |  | a \\| b |"
    closed = f"| {stamp(50)} | 10 | {stamp(45)} | closed |"
    path.write_text(path.read_text(encoding="utf-8") + "\n".join([older, latest, closed]), encoding="utf-8")
    assert run("timebox", "done") == 0
    assert message in capsys.readouterr().out
    rows = path.read_text(encoding="utf-8").splitlines()[-3:]
    assert (rows[0], rows[2]) == (older, closed), "closing changed another row"
    assert rows[1].startswith(latest.split("|  |")[0]) and "|  |" not in rows[1], "the latest open row wasn't closed"


def test_a_started_time_box_can_be_closed_once(logs, capsys):
    """A new time box is left open until done, and a second done finds none open and changes nothing."""
    folder, run = logs
    assert run("timebox", "45", text="urgent fix") == 0
    assert "| 45 |  | urgent fix |" in (folder / "timebox_log.md").read_text(encoding="utf-8")
    run("timebox", "done")
    before = read_files(folder)
    assert run("timebox", "done") == 0
    assert "No time box is open." in capsys.readouterr().out
    assert read_files(folder) == before, "a second done changed a file"


def test_logging_refuses_empty_text_a_missing_file_or_a_repo(logs, capsys):
    """Each is refused with its reason, and nothing is written."""
    folder, run = logs
    before = read_files(folder)
    assert run("idea", "quick", text=" \n") == 1
    assert "no text" in capsys.readouterr().err
    (folder / ".git").mkdir()
    assert run("idea", "quick", text="x") == 1
    assert "inside the Git repo" in capsys.readouterr().err
    (folder / ".git").rmdir()
    assert read_files(folder) == before, "a refused idea was written"
    (folder / "ideas.md").unlink()
    assert run("idea", "quick", text="x") == 1
    assert "Run /daily-focus setup" in capsys.readouterr().err


@pytest.mark.parametrize("minutes", ["0", "-5", "1.5", "soon"])
def test_time_box_needs_whole_minutes(logs, minutes):
    """A budget that isn't a whole number above 0 is rejected before anything is logged."""
    with pytest.raises(SystemExit):
        logs[1]("timebox", minutes, text="x")
