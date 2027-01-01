"""Tests for the secret scan of a PR's commits, which uses main's gitleaks settings."""

import os
import subprocess

from _paths import REPO_ROOT, SCRIPTS_DIR
from _stubs import write_stub

SCRIPT = SCRIPTS_DIR / "git" / "git_validate_secret_scan.sh"


def run_scan(tmp_path, gitleaks_exit=0, head_sha="HEAD"):
    """Run the scan with stubs for go and gitleaks that log their arguments, and return the result and log."""
    log = tmp_path / "log"
    # the stub gitleaks starts off PATH, so the scan fails unless it runs the one the stub go installs
    (tmp_path / "installed").mkdir()
    go_stub = '#!/bin/bash\necho "go $*" >> "$STUB_LOG"\nln -s "${0%/*}/installed/gitleaks" "$GOBIN/gitleaks"\n'
    write_stub(tmp_path / "go", go_stub)
    gitleaks_stub = f'#!/bin/bash\necho "gitleaks $*" >> "$STUB_LOG"\nexit {gitleaks_exit}\n'
    write_stub(tmp_path / "installed" / "gitleaks", gitleaks_stub)
    env = {**os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}", "STUB_LOG": str(log)}
    result = subprocess.run(
        [str(SCRIPT), head_sha], cwd=REPO_ROOT, env=env, capture_output=True, text=True, check=False
    )
    return result, log.read_text()


def test_a_clean_pr_passes_using_the_commit_hooks_version(tmp_path):
    """A clean scan passes, with the gitleaks version the commit hook pins."""
    result, log = run_scan(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    version = log.split("gitleaks/v8@")[1].split()[0]
    assert f"rev: {version}\n" in (REPO_ROOT / ".pre-commit-config.yaml").read_text(), f"installed {version}"


def test_a_pr_cannot_excuse_its_own_secrets(tmp_path):
    """The scan reads only the PR's commits, and ignores gitleaks:allow comments, which a PR could add."""
    _, log = run_scan(tmp_path)
    assert "--ignore-gitleaks-allow" in log, "a PR could hide a secret with a gitleaks:allow comment"
    assert "--log-opts=HEAD..HEAD --diff-merges=first-parent" in log, "the scan no longer covers the PR's commits"


def test_a_found_secret_fails_and_says_how_to_clear_a_false_alarm(tmp_path):
    """A secret fails the check, with what to do next."""
    result, _ = run_scan(tmp_path, gitleaks_exit=1)
    assert result.returncode == 1, "a found secret must fail the check"
    assert ".gitleaksignore in a separate PR" in result.stdout, result.stdout


def test_a_missing_commit_fails(tmp_path):
    """Gitleaks would pass when the PR's commits weren't fetched, so the script fails first."""
    result, log = run_scan(tmp_path, head_sha="1" * 40)
    assert result.returncode == 1, "a missing commit must fail the check"
    assert "gitleaks git" not in log, "the scan ran without the PR's commits"
