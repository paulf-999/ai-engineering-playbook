"""Tests for the context cost report, which tables each src/claude/ file's tokens and when it loads."""

import subprocess

import pytest
from _git_repo import isolated_git_repo
from _paths import SCRIPTS_DIR

SCRIPT = SCRIPTS_DIR / "claude_report_context_cost.sh"
REPORT = "maintenance/context_cost.md"
# 400 characters is an estimated 100 tokens
HUNDRED_TOKENS = "x" * 399 + "\n"


def config_repo(tmp_path):
    """Make a git repo holding one always-on, one preference, one path-scoped, one on-demand and four README files."""
    env = isolated_git_repo(tmp_path)
    files = {
        # HTML comments are stripped before Claude loads a file, so this still counts as 100 tokens
        "src/claude/CLAUDE.md": "<!-- created: 2026-11-13 -->\n" + HUNDRED_TOKENS,
        # a preference loads every session, unless the user opts out with PREFERENCES=0
        "src/claude/rules/always_on/02_preferences/taste.md": HUNDRED_TOKENS,
        "src/claude/rules/scoped.md": '---\npaths:\n  - "**/*.py"\n  - "**/*.sh"\n---\n' + HUNDRED_TOKENS,
        "src/claude/rules/on_demand/guide.md": HUNDRED_TOKENS,
        # a README in any folder never installs, so the report leaves it out
        "src/claude/rules/always_on/01_standards/README.md": HUNDRED_TOKENS,
        "src/claude/_templates/README.md": HUNDRED_TOKENS,
        "src/claude/hooks/README.md": HUNDRED_TOKENS,
        "src/claude/README.md": HUNDRED_TOKENS,
    }
    for path, text in files.items():
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).write_text(text)
    (tmp_path / "maintenance").mkdir(parents=True)
    subprocess.run(["git", "add", "."], cwd=tmp_path, env=env, check=True)
    return env


# the fixture's one on-demand file
ON_DEMAND_ROWS = ("| 1 | `rules/on_demand/guide.md` | ~100 |",)


def run_report(tmp_path, env, *args):
    """Run the report script from the test repo's root and return the result."""
    command = ["bash", str(SCRIPT), *args]
    return subprocess.run(command, cwd=tmp_path, env=env, capture_output=True, text=True, check=False)


def write_report(tmp_path, env):
    """Write the report, failing with the script's output if that doesn't work, and return its text."""
    result = run_report(tmp_path, env)
    assert result.returncode == 0, f"writing the report should succeed:\n{result.stdout}{result.stderr}"
    return (tmp_path / REPORT).read_text()


def test_report_lists_every_session_files_and_totals_the_rest(tmp_path):
    """The report lists each every-session file, and gives one rounded row each for path-scoped and on-demand files."""
    report = write_report(tmp_path, config_repo(tmp_path))
    every, _, rest = report.partition("## 💤 Only When Needed")
    assert "| 1 | `CLAUDE.md` | ~100 |" in every and "| | **Subtotal** | **~100** |" in every, (
        "CLAUDE.md loads every session"
    )
    assert all(name not in report for name in ("guide.md", "scoped.md", "`README.md`")), (
        "only every-session files are listed by name"
    )
    assert "| 📂 Path-scoped rules, with matching files | 1 | ~100 |" in rest, "the path-scoped file is totalled"
    assert "| 💤 On demand, via a pointer | 1 | ~100 |" in rest, "only the lazy rule is totalled as on demand"


def test_report_lists_preferences_apart_from_every_session_files(tmp_path):
    """A preference gets its own table, so the every-session subtotal stays what every install loads."""
    report = write_report(tmp_path, config_repo(tmp_path))
    every, _, rest = report.partition("## 👤 Every Session, Unless Opted Out")
    assert "taste.md" not in every, "a preference shouldn't count as every session for everyone"
    opted = rest.partition("## 💤")[0]
    assert "| 1 | `rules/always_on/02_preferences/taste.md` | ~100 |" in opted, "the preference gets its own table"
    assert "| | **Subtotal** | **~100** |" in opted, "the preference table has its own subtotal"


def test_a_preference_skills_description_is_listed_with_the_preferences(tmp_path):
    """The description of a skill that's a preference counts apart from what every install loads."""
    env = config_repo(tmp_path)
    skill = "skills/_claude_skills/claude-kaizen/SKILL.md"
    (tmp_path / "src/claude" / skill).parent.mkdir(parents=True)
    # a 39-character description plus its newline is an estimated 10 tokens
    (tmp_path / "src/claude" / skill).write_text("---\ndescription: " + "d" * 39 + "\n---\n")
    subprocess.run(["git", "add", "."], cwd=tmp_path, env=env, check=True)
    every, _, opted = write_report(tmp_path, env).partition("## 👤 Every Session, Unless Opted Out")
    assert skill not in every, "a preference's description shouldn't count as every session for everyone"
    assert f"| 2 | `{skill}` (description) | ~10 |" in opted and "**~110**" in opted, "it joins the preferences"


def test_terminal_lists_every_file_by_load_type(tmp_path):
    """Writing the report prints every file's tokens, with path-scoped globs, grouped by load type."""
    result = run_report(tmp_path, config_repo(tmp_path))
    scoped, _, lazy = result.stdout.partition("## 💤 On Demand")
    assert "| 1 | `rules/scoped.md` | `**/*.py`, `**/*.sh` | ~" in scoped, "a path-scoped file should list every glob"
    assert all(row in lazy for row in ON_DEMAND_ROWS), "each on-demand file should be listed in the terminal"
    assert "README.md" not in result.stdout, "a README never installs, so it shouldn't be listed"


def test_stage_rewrites_and_stages_a_stale_report(tmp_path):
    """--stage rewrites a stale report and stages it, so the commit includes it."""
    env = config_repo(tmp_path)
    write_report(tmp_path, env)
    subprocess.run(["git", "add", REPORT], cwd=tmp_path, env=env, check=True)
    (tmp_path / "src" / "claude" / "CLAUDE.md").write_text(HUNDRED_TOKENS * 2)

    local = run_report(tmp_path, env, "--stage")
    assert local.returncode == 0, f"a stale report should be fixed locally:\n{local.stdout}"
    assert "| 1 | `CLAUDE.md` | ~200 |" in (tmp_path / REPORT).read_text(), "the report should be rewritten"
    staged_files = ["git", "diff", "--cached", "--name-only"]
    staged = subprocess.run(staged_files, cwd=tmp_path, env=env, capture_output=True, text=True, check=True)
    assert REPORT in staged.stdout.split(), "the rewritten report should be staged for the commit"


@pytest.mark.parametrize(
    "described", ["agents/core/helper/AGENT.md", "skills/_group/helper/SKILL.md"], ids=["agent", "skill"]
)
def test_agents_and_skills_count_only_their_description_every_session(tmp_path, described):
    """Only an agent's or skill's description loads every session, so its files are otherwise totalled as on demand."""
    env = config_repo(tmp_path)
    files = {
        # a 39-character description plus its newline is an estimated 10 tokens
        described: "---\ndescription: " + "d" * 39 + "\n---\n" + HUNDRED_TOKENS,
        # a skill's reference file loads only while the skill runs
        "skills/_group/helper/references/_implementation.md": HUNDRED_TOKENS,
    }
    for path, text in files.items():
        (tmp_path / "src/claude" / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / "src/claude" / path).write_text(text)
    subprocess.run(["git", "add", "."], cwd=tmp_path, env=env, check=True)
    every, _, rest = write_report(tmp_path, env).partition("## 💤 Only When Needed")
    assert f"| 2 | `{described}` (description) | ~10 |" in every, "the description loads every session"
    assert "| | **Subtotal** | **~110** |" in every, "only the description adds to the every-session subtotal"
    assert "| 💤 On demand, via a pointer | 3 |" in rest, "the whole file and the reference file are on demand"
