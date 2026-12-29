"""Tests that CI's secret scan stays wired in, since a broken scan would pass without reading any files."""

import yaml
from _paths import REPO_ROOT


def test_lint_job_runs_the_full_secret_scan():
    """The lint job runs the gitleaks_all hook, set to run even when no files are staged."""
    config = yaml.safe_load((REPO_ROOT / ".pre-commit-config.yaml").read_text())
    hooks = {hook.get("alias"): hook for repo in config["repos"] for hook in repo["hooks"]}
    assert "gitleaks_all" in hooks, "no pre-commit hook has the alias gitleaks_all"
    assert hooks["gitleaks_all"].get("always_run"), "pre-commit skips gitleaks_all in CI unless always_run is true"

    workflow = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text())
    commands = [step.get("run", "") for step in workflow["jobs"]["lint"]["steps"]]
    expected = "pre-commit run gitleaks_all --hook-stage manual"
    assert any(expected in command for command in commands), f"ci.yml's lint job no longer runs `{expected}`"
