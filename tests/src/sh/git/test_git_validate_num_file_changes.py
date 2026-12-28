"""Tests for the PR file-count check, which skips generated files and PRs labelled oversized-pr."""

import os
import subprocess

import pytest
from _paths import REPO_ROOT, SCRIPTS_DIR

SCRIPT = SCRIPTS_DIR / "git" / "git_validate_num_file_changes.sh"


def run_check(labels, count, extra_env=None, extra_files=()):
    """Run the file-count check on a PR with the given labels and number of files, and return the full result."""
    env = {key: value for key, value in os.environ.items() if key != "MAX_FILES_ALLOWED"}
    changed_files = "".join(f"{name}\n" for name in [*(f"file_{index}.txt" for index in range(count)), *extra_files])
    return subprocess.run(
        ["bash", str(SCRIPT), labels, changed_files],
        cwd=REPO_ROOT,
        env={**env, **(extra_env or {})},
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize(
    ("labels", "count", "extra_env", "expected_code"),
    [
        pytest.param("", 20, None, 0, id="at_the_limit"),
        pytest.param("tests", 21, None, 1, id="over_the_limit"),
        pytest.param("tests,oversized-pr", 21, None, 0, id="oversized_label_skips"),
        pytest.param("", 21, {"MAX_FILES_ALLOWED": "25"}, 0, id="override_raises_the_limit"),
    ],
)
def test_a_pr_is_limited_to_twenty_files(labels, count, extra_env, expected_code):
    """Twenty files pass and 21 fail, unless the PR is labelled oversized-pr or MAX_FILES_ALLOWED raises the limit."""
    result = run_check(labels, count, extra_env)
    assert result.returncode == expected_code, f"expected exit {expected_code}: {result.stdout}"


def test_non_numeric_limit_fails_clearly():
    """A MAX_FILES_ALLOWED that isn't a whole number exits 1 with an explanation."""
    result = run_check("", 1, {"MAX_FILES_ALLOWED": "1.5"})
    assert result.returncode == 1, "a limit of 1.5 should fail"
    assert "must be a whole number" in result.stdout, f"expected the whole-number explanation: {result.stdout}"


def test_generated_files_dont_count():
    """Generated files, such as lock files and minified or vendored code, don't count towards the limit."""
    generated = ["uv.lock", "web/package-lock.json", "app.min.js", "site.min.css", "vendor/lib.py", "dist/app.js"]
    result = run_check("", 20, extra_files=generated)
    assert result.returncode == 0, f"generated files should be skipped: {result.stdout}"


@pytest.mark.parametrize(
    ("path", "expected_code"),
    [
        pytest.param("docs/decisions/claude_change_plans/2026/12/2026_12_27_x/1_intent.md", 0, id="intent"),
        pytest.param("docs/decisions/claude_change_plans/2026/12/2026_12_27_x/2_spec.md", 0, id="spec"),
        pytest.param("docs/decisions/claude_change_plans/2026/12/2026_12_27_x/3_plan.md", 0, id="plan"),
        pytest.param(
            "docs/decisions/claude_change_plans/2026/12/2026_12_27_x/script.py", 1, id="another_file_beside_them"
        ),
        pytest.param("docs/decisions/claude_change_plans/README.md", 1, id="the_folder_readme"),
        pytest.param("docs/decisions/claude_change_plans/2026_12_27_x/3_plan.md", 1, id="outside_a_month_folder"),
        pytest.param(
            "src/docs/decisions/claude_change_plans/2026/12/2026_12_27_x/3_plan.md", 1, id="the_same_path_elsewhere"
        ),
    ],
)
def test_only_shared_plan_files_dont_count(path, expected_code):
    """A change's three plan files don't count towards the limit, while anything else in or like that folder does."""
    result = run_check("", 20, extra_files=[path])
    assert result.returncode == expected_code, f"expected exit {expected_code}: {result.stdout}"
