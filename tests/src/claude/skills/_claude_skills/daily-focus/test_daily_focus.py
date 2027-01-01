"""daily-focus' script sets up its data folder once, keeps the user's edits and stays out of Git repos."""

import configparser
import importlib.util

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


@pytest.mark.parametrize(("name", "reason"), [("notes", "relative path"), ("{root}/notes.txt", "is a file")])
def test_setup_refuses_a_path_that_isnt_a_folder(config_dir, monkeypatch, capsys, name, reason):
    """A relative path, or one to a file, is refused with the reason, and nothing is created."""
    monkeypatch.chdir(config_dir)
    (config_dir / "notes.txt").write_text("mine\n")
    monkeypatch.setenv("DAILY_FOCUS_DIR", name.format(root=config_dir))
    assert daily_focus.main(["setup"]) == 1
    assert reason in capsys.readouterr().err
    assert read_files(config_dir) == {"notes.txt": "mine\n"}, "a refused setup changed something"
