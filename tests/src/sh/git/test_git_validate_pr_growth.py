"""Tests for the over-engineering check, which scores a PR on its size and on how much it grows the files it rewrites,
and explains each reason."""

import os
import subprocess

import pytest
from _paths import REPO_ROOT, SCRIPTS_DIR

SCRIPT = SCRIPTS_DIR / "git" / "git_validate_pr_growth.sh"
SETTINGS = ("MAX_LINES_ALLOWED", "GROWTH_MIN_DELETIONS", "GROWTH_RATIO", "GROWTH_SKIP_PATHS", "GITHUB_STEP_SUMMARY")


def run_check(file_changes, extra_env=None, labels=""):
    """Run the check on the labels and (additions, deletions, filename) triples, and return the full result."""
    env = {key: value for key, value in os.environ.items() if key not in SETTINGS}
    changed_lines = "".join(f"{added}\t{removed}\t{filename}\n" for added, removed, filename in file_changes)
    return subprocess.run(
        ["bash", str(SCRIPT), labels, changed_lines],
        cwd=REPO_ROOT,
        env={**env, **(extra_env or {})},
        capture_output=True,
        text=True,
        check=False,
    )


# --- growth indicator tests ---


@pytest.mark.parametrize(
    ("file_changes", "extra_env", "flagged"),
    [
        pytest.param([(41, 20, "a.py")], None, ["a.py"], id="over_twice_is_over_engineered"),
        pytest.param([(40, 20, "a.py")], None, [], id="twice_is_fine"),
        pytest.param([(100, 19, "a.py")], None, [], id="small_edit_not_a_rewrite"),
        pytest.param([(150, 0, "new.py")], None, [], id="new_file_not_a_rewrite"),
        pytest.param([(900, 100, "uv.lock")], None, [], id="generated_file_skipped"),
        pytest.param([(10, 20, "a.py"), (90, 30, "b.py")], None, ["b.py"], id="only_second_file_grows"),
        pytest.param([(100, 20, "docs/x.md")], {"GROWTH_SKIP_PATHS": "*.snap,docs/*"}, [], id="skip_path"),
        pytest.param([(50, 20, "a.py")], {"GROWTH_RATIO": "3"}, [], id="ratio_override"),
        pytest.param([(11, 5, "a.py")], {"GROWTH_MIN_DELETIONS": "5"}, ["a.py"], id="min_deletions_override"),
        pytest.param([(30, 0, "new.py")], {"GROWTH_MIN_DELETIONS": "0"}, [], id="zero_minimum_skips_new_files"),
    ],
)
def test_growth_flags_each_file_that_more_than_doubles(file_changes, extra_env, flagged):
    """A rewritten file that more than doubles trips the growth indicator, names the file and fails."""
    result = run_check(file_changes, extra_env)
    verdict = "yes" if flagged else "no"
    assert result.returncode == (1 if flagged else 0), f"expected verdict {verdict}: {result.stdout}"
    assert f"Over-engineered: {verdict}" in result.stdout, f"expected the verdict line: {result.stdout}"
    for _added, _removed, filename in file_changes:
        annotated = f"::error file={filename}::" in result.stdout
        assert annotated == (filename in flagged), f"{filename} annotated={annotated}: {result.stdout}"


def test_each_flagged_file_says_why():
    """A flagged file's reason gives the lines removed, the rewrite threshold, the lines added and the ratio."""
    result = run_check([(100, 23, "x.sh")])
    reason = (
        "23 lines removed, so it counts as a rewrite (20 or more). "
        "It then added 100 lines, 4.34 times the lines removed, over the 2x limit."
    )
    assert f"::error file=x.sh::{reason}" in result.stdout, f"expected the annotation: {result.stdout}"
    assert f"- x.sh: {reason}" in result.stdout, f"expected the summary line: {result.stdout}"


# --- size indicator tests ---


@pytest.mark.parametrize(
    ("file_changes", "labels", "extra_env", "row"),
    [
        pytest.param([(150, 0, "a.py"), (50, 0, "b.md")], "", None, "| ✅ ok | 200 lines changed", id="at_limit"),
        pytest.param([(150, 0, "a.py"), (51, 0, "b.md")], "", None, "| ❌ tripped | 201 lines", id="over"),
        pytest.param([(500, 0, "a.py")], "tests,oversized-pr", None, "| ⏭️ skipped |", id="oversized_label_skips"),
        pytest.param([(250, 0, "a.py")], "", {"MAX_LINES_ALLOWED": "300"}, "| ✅ ok | 250 lines", id="override_raises"),
    ],
)
def test_size_indicator_trips_over_the_line_limit(file_changes, labels, extra_env, row):
    """More than 200 changed lines trips the size indicator, unless labelled oversized-pr or the limit is raised."""
    result = run_check(file_changes, extra_env, labels)
    assert row in result.stdout, f"expected the size row {row!r}: {result.stdout}"
    assert result.returncode == (1 if "tripped" in row else 0), f"unexpected exit: {result.stdout}"


@pytest.mark.parametrize(
    ("file_changes", "score"),
    [
        pytest.param([(201, 0, "a.py")], "yes (1 of 2 indicators tripped)", id="size_only"),
        pytest.param([(250, 100, "a.py")], "yes (2 of 2 indicators tripped)", id="both"),
    ],
)
def test_verdict_shows_the_score(file_changes, score):
    """The verdict line counts how many of the two indicators tripped."""
    result = run_check(file_changes)
    assert f"Over-engineered: {score}" in result.stdout, f"expected {score!r}: {result.stdout}"


def test_verdict_and_reasons_are_written_to_the_job_summary(tmp_path):
    """In GitHub Actions, the verdict, the indicator table and each reason also go to the job summary."""
    summary = tmp_path / "summary.md"
    run_check([(41, 20, "a.py")], {"GITHUB_STEP_SUMMARY": str(summary)})
    text = summary.read_text()
    for expected in ("Over-engineered: yes (1 of 2 indicators tripped)", "| 🎈 Rewritten-file growth |", "- a.py: "):
        assert expected in text, f"expected {expected!r} in the summary: {text}"


# --- setting tests ---


@pytest.mark.parametrize("variable", ["MAX_LINES_ALLOWED", "GROWTH_MIN_DELETIONS", "GROWTH_RATIO"])
@pytest.mark.parametrize("bad_value", ["abc", "-5", "1.5"])
def test_non_numeric_setting_fails_clearly(variable, bad_value):
    """A setting that isn't a whole number exits 1 with an explanation."""
    result = run_check([(1, 0, "a.py")], {variable: bad_value})
    assert result.returncode == 1, f"{variable}={bad_value!r} should fail"
    assert f"{variable} must be a whole number" in result.stdout, f"expected the explanation: {result.stdout}"
