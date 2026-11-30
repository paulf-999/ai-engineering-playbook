"""Tests for the PR scope check, which fails a changed file outside the paths a PR's Scope section declares."""

import subprocess

import pytest
from _paths import REPO_ROOT, SCRIPTS_DIR

SCRIPT = SCRIPTS_DIR / "git" / "git_validate_pr_scope.sh"
SUMMARY = "# Summary\n\nTouches `docs/` and `README.md`.\n\n"
NEXT_SECTION = "\n## :link: Related Issue(s)\n\n- `tests/`\n"


def scope_body(*paths):
    """Return a PR body whose Scope section declares each given path, with backticked paths elsewhere too."""
    bullets = "".join(f"- `{path}`\n" for path in paths)
    return f"{SUMMARY}## :dart: Scope\n\nList each folder or file:\n\n{bullets}{NEXT_SECTION}"


def run_check(body, changed_files, labels="", author="a-contributor"):
    """Run the scope check on the given PR body, changed files, labels and author, and return the full result."""
    return subprocess.run(
        ["bash", str(SCRIPT), body, "\n".join(changed_files), labels, author],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize(
    ("body", "changed_files", "labels", "author", "expected_code"),
    [
        pytest.param(scope_body("src/git/", "tests/"), ["src/git/a.sh", "tests/b.py"], "", "dev", 0, id="all_in_scope"),
        pytest.param(scope_body("src/git/"), ["src/git/a.sh", "Makefile"], "", "dev", 1, id="root_file_needs_slash"),
        pytest.param(scope_body("/"), ["Makefile", "README.md"], "", "dev", 0, id="slash_covers_root_files"),
        pytest.param(scope_body("/").replace("\n", "\r\n"), ["Makefile"], "", "dev", 0, id="windows_line_endings"),
        pytest.param(scope_body("/"), ["docs/a.md"], "", "dev", 1, id="slash_covers_only_root_files"),
        pytest.param(scope_body("src/sh/"), ["src/shared/a.sh"], "", "dev", 1, id="no_sibling_folder_match"),
        pytest.param(scope_body("docs/a.md"), ["docs/a.md"], "", "dev", 0, id="exact_file_match"),
        pytest.param(scope_body("docs/a.md"), ["docs/a.md.bak"], "", "dev", 1, id="file_is_not_a_prefix"),
        pytest.param(SUMMARY + NEXT_SECTION, ["docs/a.md"], "", "dev", 1, id="no_section"),
        pytest.param(scope_body(), ["docs/a.md"], "", "dev", 1, id="empty_section"),
        pytest.param(scope_body("src/"), ["docs/a.md", "tests/b.py"], "", "dev", 1, id="paths_elsewhere_ignored"),
        pytest.param(scope_body("src/"), ["docs/a.md"], "bug,scope-exempt", "dev", 0, id="scope_exempt_skips"),
        pytest.param("", ["docs/a.md"], "", "dependabot[bot]", 0, id="dependabot_skips"),
    ],
)
def test_changed_files_stay_in_the_declared_scope(body, changed_files, labels, author, expected_code):
    """Files inside the declared paths pass, and any outside, or nothing declared, fail unless exempt."""
    result = run_check(body, changed_files, labels, author)
    assert result.returncode == expected_code, f"expected exit {expected_code}: {result.stdout}"


def test_a_failure_names_each_out_of_scope_file():
    """A failure lists every file outside the Scope, and none inside it, so the author knows what to fix."""
    result = run_check(scope_body("src/"), ["src/a.sh", "docs/b.md", "Makefile"])
    assert "ERROR" in result.stdout, f"expected an ERROR: {result.stdout}"
    assert "docs/b.md" in result.stdout and "Makefile" in result.stdout, f"expected both files: {result.stdout}"
    assert "src/a.sh" not in result.stdout, f"an in-scope file was listed: {result.stdout}"


def test_the_template_has_a_scope_section():
    """The PR template has the Scope heading the script reads, so renaming it can't break every PR."""
    template = (REPO_ROOT / ".github" / "pull_request_template.md").read_text()
    assert "\n## :dart: Scope\n" in template, "the template should have a '## :dart: Scope' section"
    assert 'SCOPE_HEADING="## :dart: Scope"' in SCRIPT.read_text(), "the script should read the same heading"
