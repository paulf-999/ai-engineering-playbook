"""Tests for the PR line-count check, which skips generated files and PRs labelled oversized-pr, and warns when a PR
grows a file it rewrites."""

import os
import subprocess

import pytest
from _paths import REPO_ROOT, SCRIPTS_DIR

SCRIPT = SCRIPTS_DIR / "git" / "git_validate_num_line_changes.sh"
OVERRIDES = ("MAX_LINES_ALLOWED", "GROWTH_MIN_DELETIONS", "GROWTH_RATIO", "GROWTH_SKIP_PATHS")


def run_check(labels, file_changes, extra_env=None):
    """Run the line-count check on the labels and (additions, deletions, filename) triples, and return the result."""
    env = {key: value for key, value in os.environ.items() if key not in OVERRIDES}
    changed_lines = "".join(f"{added}\t{removed}\t{filename}\n" for added, removed, filename in file_changes)
    return subprocess.run(
        ["bash", str(SCRIPT), labels, changed_lines],
        cwd=REPO_ROOT,
        env={**env, **(extra_env or {})},
        capture_output=True,
        text=True,
        check=False,
    )


# --- limit tests ---


@pytest.mark.parametrize(
    ("labels", "file_changes", "extra_env", "expected_code"),
    [
        pytest.param("", [(150, 0, "a.py"), (40, 10, "b.md")], None, 0, id="at_the_limit"),
        pytest.param("tests", [(150, 0, "a.py"), (41, 10, "b.md")], None, 1, id="over_the_limit"),
        pytest.param("oversized-pr", [(5000, 0, "a.py")], None, 0, id="oversized_label_skips"),
        pytest.param("", [(250, 0, "a.py")], {"MAX_LINES_ALLOWED": "300"}, 0, id="override_raises"),
        pytest.param(
            "",
            [(200, 0, "a.py"), (900, 0, "uv.lock"), (900, 0, "web/package-lock.json"), (900, 0, "vendor/x.py")],
            None,
            0,
            id="generated_files_dont_count",
        ),
    ],
)
def test_a_pr_is_limited_to_two_hundred_lines(labels, file_changes, extra_env, expected_code):
    """Two hundred lines pass and 201 fail, skipping generated files, unless labelled oversized-pr or raised."""
    result = run_check(labels, file_changes, extra_env)
    assert result.returncode == expected_code, f"expected exit {expected_code}: {result.stdout}"


# --- growth tests ---


@pytest.mark.parametrize(
    ("labels", "file_changes", "extra_env", "warns"),
    [
        pytest.param("", [(41, 20, "a.py")], None, True, id="over_twice_warns"),
        pytest.param("", [(40, 20, "a.py")], None, False, id="twice_is_fine"),
        pytest.param("", [(100, 19, "a.py")], None, False, id="small_edit_not_a_rewrite"),
        pytest.param("", [(150, 0, "new.py")], None, False, id="new_file_not_a_rewrite"),
        pytest.param("", [(900, 100, "uv.lock")], None, False, id="generated_file_skipped"),
        pytest.param("", [(100, 20, "docs/x.md")], {"GROWTH_SKIP_PATHS": "*.snap,docs/*"}, False, id="skip_path"),
        pytest.param("", [(50, 20, "a.py")], {"GROWTH_RATIO": "3"}, False, id="ratio_override"),
        pytest.param("", [(11, 5, "a.py")], {"GROWTH_MIN_DELETIONS": "5"}, True, id="min_deletions_override"),
        pytest.param("oversized-pr", [(5000, 100, "a.py")], None, True, id="oversized_label_still_warns"),
    ],
)
def test_growth_of_a_rewritten_file_warns_but_passes(labels, file_changes, extra_env, warns):
    """A rewritten file that more than doubles warns by name, and growth never fails the check."""
    result = run_check(labels, file_changes, extra_env)
    assert result.returncode == 0, f"growth should never fail the check: {result.stdout}"
    filename = file_changes[0][2]
    assert (f"::warning file={filename}" in result.stdout) == warns, f"expected warns={warns}: {result.stdout}"


# --- override tests ---


@pytest.mark.parametrize("variable", ["MAX_LINES_ALLOWED", "GROWTH_MIN_DELETIONS", "GROWTH_RATIO"])
@pytest.mark.parametrize("bad_value", ["abc", "-5", "1.5"])
def test_non_numeric_setting_fails_clearly(variable, bad_value):
    """A limit or growth setting that isn't a whole number exits 1 with an explanation."""
    result = run_check("", [(1, 0, "a.py")], {variable: bad_value})
    assert result.returncode == 1, f"{variable}={bad_value!r} should fail"
    assert f"{variable} must be a whole number" in result.stdout, f"expected the explanation: {result.stdout}"
