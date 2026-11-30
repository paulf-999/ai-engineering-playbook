"""Tests for the PR risk-level check, which needs exactly one allowed level ticked and skips release/ and Dependabot."""

import re
import subprocess

import pytest
from _paths import REPO_ROOT, SCRIPTS_DIR

SCRIPT = SCRIPTS_DIR / "git" / "git_validate_risk_level.sh"
TYPE_SECTION = "## Type of PR Change\n\n- [x] :sparkles: **Feature**: Non-breaking; adds new functionality.\n"


def risk_section(low="[ ]", medium="[ ]", high="[ ]"):
    """Return a PR body's risk-level section, with each box ticked or not as given."""
    return (
        "## :traffic_light: Risk Level\n\nChoose one:\n\n"
        f"- {low} `low-risk`: throwaway code that only affects you.\n"
        f"- {medium} `medium-risk`: others rely on it, but it rolls back cleanly.\n"
        f"- {high} `high-risk`: a failure can't be fully undone, spreads to other teams, or touches sensitive data.\n"
    )


def run_check(body, branch="feature/some_change", author="a-contributor"):
    """Run the risk-level check on the given PR body, branch and author, and return the full result."""
    return subprocess.run(
        ["bash", str(SCRIPT), body, branch, author],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize(
    ("body", "branch", "author", "expected_code"),
    [
        pytest.param(TYPE_SECTION + risk_section(medium="[x]"), "feature/a", "dev", 0, id="one_ticked"),
        pytest.param(risk_section(high="[X]"), "feature/a", "dev", 0, id="capital_x_counts"),
        pytest.param(TYPE_SECTION + risk_section(), "feature/a", "dev", 1, id="none_ticked_and_other_box_ignored"),
        pytest.param(risk_section(low="[x]", high="[x]"), "feature/a", "dev", 1, id="two_ticked"),
        pytest.param(risk_section("[x]", "[x]", "[x]"), "feature/a", "dev", 1, id="three_ticked"),
        pytest.param(risk_section(), "release/bulk_change", "dev", 0, id="release_branch_skips"),
        pytest.param(risk_section(), "feature/a", "dependabot[bot]", 0, id="dependabot_skips"),
    ],
)
def test_a_pr_ticks_exactly_one_risk_level(body, branch, author, expected_code):
    """Exactly one ticked level passes and none or several fail, unless it's a release/ branch or Dependabot's PR."""
    result = run_check(body, branch, author)
    assert result.returncode == expected_code, f"expected exit {expected_code}: {result.stdout}"


def test_a_failure_lists_the_allowed_levels():
    """A failure explains itself and names every allowed level, so the author knows what to tick."""
    result = run_check(risk_section())
    assert "ERROR" in result.stdout, f"expected an ERROR: {result.stdout}"
    for level in ("low-risk", "medium-risk", "high-risk"):
        assert level in result.stdout, f"expected {level} in the error: {result.stdout}"


def test_the_template_offers_the_scripts_levels():
    """The PR template's Risk Level boxes name exactly the script's levels, so editing one can't break every PR."""
    template = (REPO_ROOT / ".github" / "pull_request_template.md").read_text()
    risk_section_text = template.split("## :traffic_light: Risk Level", 1)[1].split("\n## ", 1)[0]
    template_levels = re.findall(r"^- \[ \] `([a-z-]+)`", risk_section_text, flags=re.MULTILINE)
    script_levels = re.search(r"^ALLOWED_RISK_LEVELS=\((.*)\)$", SCRIPT.read_text(), flags=re.MULTILINE).group(1)
    assert template_levels == re.findall(r'"([^"]+)"', script_levels), f"template levels: {template_levels}"
