"""Tests that the PR governance workflow stays safe under pull_request_target, which runs with main's token.

It sits in tests/github/, not tests/.github/, because pytest skips folders whose names start with a dot.
"""

import yaml
from _paths import REPO_ROOT

WORKFLOW_PATH = REPO_ROOT / ".github" / "workflows" / "pr_governance.yml"
WORKFLOW_TEXT = WORKFLOW_PATH.read_text()
WORKFLOW = yaml.safe_load(WORKFLOW_TEXT)
# the check names the ruleset and the PR process rely on, so renaming a job can't silently drop a required check
CHECK_NAMES = {
    "PR size: check it's within the file limit",
    "PR rules: lines, open PRs, skill versions and risk level",
    "Over-engineering",
    "Secrets: scan with main's settings",
}


def _all_steps():
    """Return every step of every job in the workflow."""
    return [step for job in WORKFLOW["jobs"].values() for step in job["steps"]]


def test_it_runs_only_on_pull_request_target():
    """The workflow runs only on pull_request_target, so it always uses main's copy of itself and its scripts."""
    # PyYAML reads the bare key `on` as True
    triggers = WORKFLOW.get("on", WORKFLOW.get(True))
    assert list(triggers) == ["pull_request_target"], f"unexpected triggers: {list(triggers)}"


def test_its_token_can_only_read():
    """The token can only read, and no job widens it, since this workflow sees untrusted PR text."""
    assert set(WORKFLOW["permissions"].values()) == {"read"}, f"top-level permissions: {WORKFLOW['permissions']}"
    widened = [name for name, job in WORKFLOW["jobs"].items() if "permissions" in job]
    assert not widened, f"these jobs set their own permissions: {widened}"
    assert "secrets." not in WORKFLOW_TEXT, "the workflow must not use secrets"


def test_it_never_checks_out_the_pr():
    """Every checkout takes main and keeps no credentials, so no PR code is ever checked out or run."""
    checkouts = [step for step in _all_steps() if step.get("uses", "").startswith("actions/checkout@")]
    assert checkouts, "each job should check out main's scripts"
    for step in checkouts:
        options = step.get("with", {})
        assert "ref" not in options and "repository" not in options, f"a checkout picks another ref: {options}"
        assert options.get("persist-credentials") is False, f"a checkout keeps its credentials: {options}"


def test_it_keeps_every_check_name():
    """Each governance check keeps the exact name the ruleset requires."""
    names = {job["name"] for job in WORKFLOW["jobs"].values()}
    assert names == CHECK_NAMES, f"missing: {CHECK_NAMES - names}, unexpected: {names - CHECK_NAMES}"


def test_each_pr_rule_runs_even_if_another_fails():
    """The combined job runs each rule's script in its own step, which an earlier failure doesn't skip."""
    rules = [step for step in WORKFLOW["jobs"]["pr_rules"]["steps"] if "src/sh/git/" in step.get("run", "")]
    assert [step["run"].split()[0] for step in rules] == [
        "src/sh/git/git_validate_num_line_changes.sh",
        "src/sh/git/git_validate_open_prs.sh",
        "src/sh/git/git_validate_skill_versions.sh",
        "src/sh/git/git_validate_risk_level.sh",
    ], "each rule needs its own step"
    skippable = [step["name"] for step in rules if step.get("if") != "${{ !cancelled() }}"]
    assert not skippable, f"an earlier failure would skip these rules: {skippable}"


def test_no_run_line_interpolates_an_expression():
    """No run: line holds a ${{ }} expression, so untrusted PR text reaches scripts only through env."""
    interpolated = [step["run"] for step in _all_steps() if "${{" in step.get("run", "")]
    assert not interpolated, f"these run: lines interpolate an expression, so pass it through env: {interpolated}"


def test_the_secret_scan_reads_the_pr_only_as_data():
    """The scan job has main's full history, and fetches the PR's commits without checking them out."""
    checkout, *others = WORKFLOW["jobs"]["secrets"]["steps"]
    assert checkout["with"].get("fetch-depth") == 0, "without main's history, the scan can't tell which commits are new"
    assert [step["run"] for step in others] == [
        'git fetch --no-tags origin "${HEAD_SHA}"',
        'src/sh/git/git_validate_secret_scan.sh "${HEAD_SHA}"',
    ], "the job should only fetch the PR's commits, then run main's script on them"
