"""git-review-pr's posting script stops a comment holding a secret, posts a clean one, and never echoes a secret.

Each test runs the script with a fake gh that records its arguments and the comment it was sent, so nothing reaches
GitHub.

Sample secrets are built by joining pieces, so this file holds no literal that secret scanners or the private-key
pre-commit hook would flag.
"""

import os
import subprocess

import pytest
from _paths import REPO_ROOT

SCRIPT = REPO_ROOT / "src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh"

SECRETS = {
    "aws": "AKIA" + "ABCDEFGHIJKLMNOP",
    "pem": "-----BEGIN " + "RSA PRIVATE" + " KEY-----",
    "github": "gh" + "p_" + "a" * 36,
    "github_fine_grained": "github" + "_pat_" + "g" * 30,
    "slack": "xo" + "xb-" + "1234-abcd",
    "anthropic": "sk" + "-ant-" + "api03-" + "b" * 24,
    "openai": "key is sk" + "-proj-" + "c" * 24,
    "google": "AI" + "za" + "d" * 35,
    "stripe": "sk" + "_live_" + "e" * 16,
    "key_value": "password = " + "hunter2hunter2",
    "json_pair": '{"api_key": "' + "f" * 12 + '"}',
    "single_quoted_pair": "{'api_key': '" + "h" * 12 + "'}",
    "upper_case_key": "PASSWORD=" + "hunter2hunter2",
}
SAFE = {
    "prose": "The token is read from an environment variable, never hard-coded.",
    "short_value": "password: abc",
    "hyphenated": "See task-runner-configuration-file-for-the-vm for details.",
    "live_word": "the disk_live_metrics_dashboard_panel is unchanged",
}


FAKE_GH = """#!/bin/bash
printf '%s\\n' "$*" > "${GH_LOG}"
cat > "${GH_LOG}.body"
exit "${GH_EXIT:-0}"
"""


@pytest.fixture
def run_script(tmp_path):
    """Return a function that writes a comment, runs the script on it, and gives the result and the fake gh's log."""
    (tmp_path / "bin").mkdir()
    (tmp_path / "bin/gh").write_text(FAKE_GH)
    (tmp_path / "bin/gh").chmod(0o755)
    comment, log = tmp_path / "comment.md", tmp_path / "gh.log"

    def run(text, *args, gh_exit=0):
        if text is not None:
            comment.write_text(f"**Claude review — PR #1**\n\n{text}\n")
        path = f"{tmp_path / 'bin'}:{os.environ['PATH']}"
        env = {**os.environ, "PATH": path, "GH_LOG": str(log), "GH_EXIT": str(gh_exit)}
        command = ["bash", str(SCRIPT), *[str(comment) if arg == "FILE" else arg for arg in args]]
        return subprocess.run(command, capture_output=True, text=True, check=False, env=env), log

    return run


CHECK = ("check", "FILE")
POST = ("post", "org/repo", "7", "FILE")


@pytest.mark.parametrize("command", [CHECK, POST], ids=["check", "post"])
@pytest.mark.parametrize("name", sorted(SECRETS))
def test_a_secret_is_never_posted_or_echoed(name, command, run_script):
    """Every secret shape the doc lists exits 1, printing only its line number, and never reaches gh."""
    result, log = run_script(SECRETS[name], *command)
    assert result.returncode == 1, f"{name} sample was not flagged: {result.stderr}"
    assert result.stdout + result.stderr == "Likely secret on line: 3\n", "only the line number should print"
    assert not log.exists(), "a comment holding a secret was sent to gh"


@pytest.mark.parametrize("name", sorted(SAFE))
def test_a_clean_comment_is_posted_in_full(name, run_script):
    """Ordinary review text, including hyphenated words and short values, is posted unchanged."""
    result, log = run_script(SAFE[name], *POST)
    assert result.returncode == 0, f"{name} text was wrongly stopped: {result.stderr}"
    assert log.read_text() == "pr comment 7 --repo org/repo --body-file -\n"
    assert log.with_name("gh.log.body").read_text() == f"**Claude review — PR #1**\n\n{SAFE[name]}\n"


def test_checking_a_clean_comment_posts_nothing(run_script):
    """The check command alone, as a dry run uses, never calls gh."""
    result, log = run_script("Looks good.", *CHECK)
    assert result.returncode == 0 and not log.exists(), "a check should pass without calling gh"


def test_an_earlier_comment_is_updated(run_script):
    """With a comment id, that comment is updated rather than a new one posted."""
    result, log = run_script("Looks good.", *POST, "99")
    assert result.returncode == 0, result.stderr
    assert log.read_text().startswith("api -X PATCH repos/org/repo/issues/comments/99 -F body=@- ")
    assert log.with_name("gh.log.body").read_text() == "**Claude review — PR #1**\n\nLooks good.\n"


def test_a_grep_that_fails_posts_nothing(run_script, tmp_path):
    """When grep itself errors, the script exits 2, so an unread comment is never taken as clean."""
    grep = tmp_path / "bin/grep"
    grep.write_text("#!/bin/bash\nexit 2\n")
    grep.chmod(0o755)
    result, log = run_script("Looks good.", *POST)
    assert result.returncode == 2 and not log.exists(), "a failed grep should exit 2 and post nothing"


@pytest.mark.parametrize(
    ("text", "command"),
    [
        (None, POST),
        ("Fine.", ("post", "org/repo", "7; ls", "FILE")),
        ("Fine.", (*POST, "9; ls")),
        ("Fine.", ("post", "org/repo", "7")),
        ("Fine.", ("post", "org/repo", "7", os.devnull)),
    ],
    ids=["missing_file", "bad_number", "bad_comment_id", "no_file_argument", "empty_file"],
)
def test_a_check_that_cannot_run_posts_nothing(text, command, run_script):
    """A missing file or a bad argument exits 2, so it's never read as a clean comment."""
    result, log = run_script(text, *command)
    assert result.returncode == 2 and not log.exists(), "a failed check should exit 2 and post nothing"


def test_a_failed_post_is_reported(run_script):
    """When gh fails, the script exits 2, so the comment isn't taken as posted."""
    assert run_script("Looks good.", *POST, gh_exit=1)[0].returncode == 2
