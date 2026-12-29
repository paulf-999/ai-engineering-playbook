"""Tests that CI's secret scan stays wired in, since a broken scan would pass without reading any files."""

import yaml
from _paths import REPO_ROOT


def test_lint_job_scans_every_commit_for_secrets():
    """The lint job checks out the full history and runs gitleaks_all, set to run even when no files are staged."""
    config = yaml.safe_load((REPO_ROOT / ".pre-commit-config.yaml").read_text())
    hooks = {hook.get("alias"): hook for repo in config["repos"] for hook in repo["hooks"]}
    assert "gitleaks_all" in hooks, "no pre-commit hook has the alias gitleaks_all"
    assert hooks["gitleaks_all"].get("always_run"), "pre-commit skips gitleaks_all in CI unless always_run is true"
    assert "--log-opts='HEAD --diff-merges=first-parent'" in hooks["gitleaks_all"]["entry"], (
        "gitleaks_all no longer scans the whole history, including changes made inside merge commits"
    )

    workflow = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text())
    steps = workflow["jobs"]["lint"]["steps"]
    checkout = next(step for step in steps if step.get("uses", "").startswith("actions/checkout@"))
    assert checkout["with"].get("fetch-depth") == 0, "without fetch-depth: 0, the scan sees only the latest commit"
    commands = [step.get("run", "") for step in steps]
    expected = "pre-commit run gitleaks_all --hook-stage manual"
    assert any(expected in command for command in commands), f"ci.yml's lint job no longer runs `{expected}`"
