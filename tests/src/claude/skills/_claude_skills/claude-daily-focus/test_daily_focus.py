"""claude-daily-focus' script sets up its data folder outside Git, logs ideas and time boxes, and gathers the brief."""

import configparser
import importlib.util
import io
import subprocess
from datetime import date, datetime, timedelta

import pytest
from _paths import REPO_ROOT

SCRIPT = REPO_ROOT / "src/claude/skills/_claude_skills/claude-daily-focus/scripts/daily_focus.py"
spec = importlib.util.spec_from_file_location("daily_focus", SCRIPT)
daily_focus = importlib.util.module_from_spec(spec)
spec.loader.exec_module(daily_focus)
# the to-do list's place in the Claude config directory
TODO_FILE = "_skill_data/claude_daily_focus/TODO.md"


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
    folder = config_dir / "_skill_data" / "claude_daily_focus"
    assert set(read_files(folder)) == {"config.ini", "ideas.md", "timebox_log.md"}
    config = configparser.ConfigParser(interpolation=None)
    config.read(folder / "config.ini", encoding="utf-8")
    assert config["paths"]["todo_file"] == str(config_dir.resolve() / TODO_FILE)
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

    return config_dir / "_skill_data" / "claude_daily_focus", run


def stamp(minutes_ago):
    """Return a time in the log's format."""
    return (datetime.now(daily_focus.UTC) - timedelta(minutes=minutes_ago)).strftime(daily_focus.STAMP)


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
    assert "Run /claude-daily-focus setup" in capsys.readouterr().err


@pytest.mark.parametrize("minutes", ["0", "-5", "1.5", "soon"])
def test_time_box_needs_whole_minutes(logs, minutes):
    """A budget that isn't a whole number above 0 is rejected before anything is logged."""
    with pytest.raises(SystemExit):
        logs[1]("timebox", minutes, text="x")


# --- brief tests ---


def noon(days_ago):
    """Return midday, local time, a number of days ago."""
    return datetime.combine(date.today() - timedelta(days=days_ago), datetime.min.time()).astimezone() + timedelta(
        hours=12
    )


def box_row(days_ago, budget, minutes, task):
    """Return a time box's row, left open when minutes is None."""
    start = noon(days_ago).astimezone(daily_focus.UTC)
    end = (start + timedelta(minutes=minutes)).strftime(daily_focus.STAMP) if minutes is not None else ""
    return f"| {start.strftime(daily_focus.STAMP)} | {budget} | {end} | {task} |\n"


@pytest.fixture
def workspace(logs, config_dir, monkeypatch):
    """A data folder whose settings name a folder of repos, and a function that commits to one of them."""
    folder, _ = logs
    repo = config_dir / "code/team/app"
    repo.mkdir(parents=True)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "/dev/null")

    def git(*arguments, **variables):
        for name, value in variables.items():
            monkeypatch.setenv(name, value)
        subprocess.run(["git", "-C", str(repo), *arguments], check=True, capture_output=True)

    def commit(subject, days_ago, author="Me"):
        when = noon(days_ago).isoformat()
        author = f"{author} <{author.lower()}@example.invalid>"
        git("commit", "--allow-empty", "-m", subject, "--author", author, GIT_COMMITTER_DATE=when)

    git("init", "-q")
    git("config", "user.name", "Me")
    git("config", "user.email", "me@example.invalid")
    config = folder / "config.ini"
    text = config.read_text(encoding="utf-8").replace("repo_folders =", f"repo_folders =\n    {config_dir / 'code'}")
    config.write_text(text.replace("git_authors =", "git_authors =\n    my-login"), encoding="utf-8")
    return folder, commit


def run_brief(capsys):
    """Run the brief and return each section's items by heading."""
    capsys.readouterr()
    assert daily_focus.main(["brief"]) == 0
    sections = [section.split(":\n- ", 1) for section in capsys.readouterr().out.strip().split("\n\n")[1:]]
    return {heading: items.split("\n- ") for heading, items in sections}


def test_brief_uses_the_last_active_day_before_today(workspace, capsys):
    """A gap is skipped, today is left out, and only the user's own commits count, under any of their names."""
    _, commit = workspace
    commit("too old", 5)
    commit("mine", 3)
    commit("merged on GitHub", 3, author="my-login")
    commit("a teammate's", 2, author="Other")
    commit("today's", 0)
    facts = run_brief(capsys)
    assert facts["Last active day"] == [(date.today() - timedelta(days=3)).isoformat()]
    assert facts["Commits that day, oldest first"] == ["app: merged on GitHub", "app: mine"]


def test_brief_reads_the_to_do_list_and_changes_nothing(workspace, config_dir, capsys):
    """The Top 3 has its dates and pending items their effort, finished ones are left out, and no file changes."""
    folder, _ = workspace
    table = "| # | Created | Item | Effort | Description |\n|---|---|---|---|---|\n"
    (config_dir / TODO_FILE).write_text(
        "## 🎯 Top 3\n\n1. #4 Write a guide (since 2026-01-02)\n2. #5 No date\n\n"
        f"## 📋 Pending Items\n\n{table}| 4 | 2026-01-02 | Write a guide | 🟢 Low | a \\| b |\n"
        "|  |  |  |  | empty |\n\n"
        f"## ✅ Completed Items\n\n{table}| 1 | 2026-01-01 | Finished | 🟢 Low | x |\n",
        encoding="utf-8",
    )
    before = read_files(folder)
    facts = run_brief(capsys)
    assert facts["Top 3"] == ["#4 Write a guide, since 2026-01-02", "#5 No date, no date"]
    assert facts["Pending to-dos"] == ["#4 Write a guide (🟢 Low)"]
    assert read_files(folder) == before, "the brief changed a file"


@pytest.mark.parametrize(("place", "item"), [("TODO.md", "#1 Old"), (TODO_FILE, "#2 New")], ids=["left", "moved"])
def test_brief_finds_a_list_an_install_moved(workspace, config_dir, capsys, place, item):
    """A config naming the list's old place reads it there, or at its new place once an install has moved it."""
    config = workspace[0] / "config.ini"
    root = config_dir.resolve()
    text = config.read_text(encoding="utf-8").replace(str(root / TODO_FILE), str(root / "TODO.md"))
    config.write_text(text, encoding="utf-8")
    (config_dir / place).write_text(f"## Top 3\n\n1. {item}\n", encoding="utf-8")
    assert run_brief(capsys)["Top 3"] == [f"{item}, no date"]


def test_brief_names_each_missing_file_and_still_works(config_dir, capsys):
    """With nothing set up, the brief runs on default settings and says what it couldn't read."""
    problems = run_brief(capsys)["Couldn't read"]
    expected = ["TODO.md is missing", "ideas.md is missing", "timebox_log.md is missing", "repo_folders is empty"]
    assert len(problems) == len(expected)
    for problem, text in zip(problems, expected):
        assert text in problem


def test_extra_line_is_the_first_that_applies(workspace, config_dir, capsys):
    """An overrun comes before an old Top 3 item, which comes before an old idea, each only from its limit up."""
    folder, _ = workspace
    log, todo, ideas = folder / "timebox_log.md", config_dir / TODO_FILE, folder / "ideas.md"
    config = folder / "config.ini"
    today = date.today()
    config.write_text(config.read_text(encoding="utf-8").replace("Monday", today.strftime("%A")), encoding="utf-8")

    def extra(minutes, top_3_age, idea_age):
        log.write_text(box_row(1, 60, None, "open") + box_row(1, 60, minutes, "fix"), encoding="utf-8")
        todo.write_text(f"## Top 3\n\n1. #4 Guide (since {today - timedelta(days=top_3_age)})\n", encoding="utf-8")
        ideas.write_text(f"| {today - timedelta(days=idea_age)} | deep | Dashboard |\n", encoding="utf-8")
        facts = run_brief(capsys)
        assert facts["Time boxes since that day began"][0] == "open: not closed"
        return facts["Extra line"][0]

    assert extra(90, 10, 30).endswith("fix, 90 min, 30 over its 60-minute budget")
    assert extra(89, 10, 30).startswith("10 days in the Top 3")
    assert extra(89, 9, 30).endswith("Dashboard")
    assert extra(89, 9, 29) == "none"
    config.write_text(
        config.read_text(encoding="utf-8").replace(today.strftime("%A"), (today + timedelta(days=1)).strftime("%A")),
        encoding="utf-8",
    )
    assert extra(89, 9, 30) == "none", "an old idea was raised on the wrong day"


@pytest.mark.parametrize(("old", "new"), [("Monday", "Mon"), ("= 50", "= half")])
def test_brief_names_a_setting_it_cannot_read(logs, capsys, old, new):
    """An unknown day or a limit that isn't a number stops the brief, naming the file."""
    config = logs[0] / "config.ini"
    config.write_text(config.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
    assert daily_focus.main(["brief"]) == 1
    assert "config.ini has a setting that can't be read" in capsys.readouterr().err


def test_brief_leaves_out_an_author_whose_name_contains_yours(workspace, capsys):
    """Names and emails match whole, in any case, so Megan's commits aren't counted as Me's."""
    _, commit = workspace
    commit("mine", 1, author="ME")
    commit("hers", 1, author="Megan")
    assert run_brief(capsys)["Commits that day, oldest first"] == ["app: mine"]


def test_brief_carries_on_past_what_it_cannot_read(workspace, config_dir, capsys):
    """A locked folder, a file that isn't text and a to-do row cut short don't stop the brief."""
    folder, commit = workspace
    commit("mine", 1)
    (folder / "ideas.md").write_bytes(b"\xff\xfe")
    (config_dir / TODO_FILE).write_text("## Pending Items\n\n| # | Item |\n| 5 |\n| 6 | Kept |\n", encoding="utf-8")
    locked = config_dir / "code/locked"
    locked.mkdir()
    locked.chmod(0)
    try:
        facts = run_brief(capsys)
    finally:
        locked.chmod(0o700)
    assert facts["Couldn't read"] == [f"{folder / 'ideas.md'} couldn't be read", f"{locked} couldn't be opened"]
    assert facts["Pending to-dos"] == ["#6 Kept (no effort set)"]
    assert facts["Commits that day, oldest first"] == ["app: mine"]
