"""Tests for the PR line-count check, which sums each file's changed lines, skips lock files and release/ branches."""

import os
import subprocess

import pytest
from _paths import REPO_ROOT, SCRIPTS_DIR

SCRIPT = SCRIPTS_DIR / "git" / "git_validate_num_line_changes.sh"


def run_check(branch, file_changes, extra_env=None):
    """Run the line-count check on (lines changed, filename) pairs, and return the full result."""
    env = {key: value for key, value in os.environ.items() if key != "MAX_LINES_ALLOWED"}
    changed_lines = "".join(f"{changes}\t{filename}\n" for changes, filename in file_changes)
    return subprocess.run(
        ["bash", str(SCRIPT), branch, changed_lines],
        cwd=REPO_ROOT,
        env={**env, **(extra_env or {})},
        capture_output=True,
        text=True,
        check=False,
    )


# --- limit tests ---


@pytest.mark.parametrize(
    ("branch", "file_changes", "extra_env", "expected_code"),
    [
        pytest.param("feature/at_limit", [(150, "a.py"), (50, "b.md")], None, 0, id="at_the_limit"),
        pytest.param("feature/too_big", [(150, "a.py"), (51, "b.md")], None, 1, id="over_the_limit"),
        pytest.param("release/bulk_change", [(5000, "a.py")], None, 0, id="release_branch_skips"),
        pytest.param("feature/custom_limit", [(250, "a.py")], {"MAX_LINES_ALLOWED": "300"}, 0, id="override_raises"),
        pytest.param(
            "feature/lock_files",
            [(200, "a.py"), (900, "uv.lock"), (900, "web/package-lock.json"), (900, "poetry.lock")],
            None,
            0,
            id="lock_files_dont_count",
        ),
    ],
)
def test_a_pr_is_limited_to_two_hundred_lines(branch, file_changes, extra_env, expected_code):
    """Two hundred lines pass and 201 fail, skipping lock files, unless on a release/ branch or the limit is raised."""
    result = run_check(branch, file_changes, extra_env)
    assert result.returncode == expected_code, f"expected exit {expected_code}: {result.stdout}"


# --- override tests ---


@pytest.mark.parametrize("bad_limit", ["abc", "-5", "1.5"])
def test_non_numeric_limit_fails_clearly(bad_limit):
    """A MAX_LINES_ALLOWED that isn't a whole number exits 1 with an explanation."""
    result = run_check("feature/small", [(1, "a.py")], {"MAX_LINES_ALLOWED": bad_limit})
    assert result.returncode == 1, f"a limit of {bad_limit!r} should fail"
    assert "must be a whole number" in result.stdout, f"expected the whole-number explanation: {result.stdout}"
