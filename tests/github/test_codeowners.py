"""Tests that every path in .github/CODEOWNERS exists and names an owner, so a rename can't orphan a high-risk path."""

from _paths import REPO_ROOT
from _problems import assert_no_problems

CODEOWNERS_PATH = REPO_ROOT / ".github" / "CODEOWNERS"
# each non-comment, non-blank line is a path followed by its owners
ENTRIES = [
    line.strip()
    for line in (CODEOWNERS_PATH.read_text().splitlines() if CODEOWNERS_PATH.exists() else [])
    if line.strip() and not line.lstrip().startswith("#")
]


def test_it_lists_at_least_one_path():
    """The file exists and lists paths, so the tests below have something to check."""
    assert ENTRIES, f"{CODEOWNERS_PATH} is missing or lists no paths"


def entry_problems(entry):
    """Return problems with a line: a path that isn't anchored or doesn't exist, or no @owner."""
    path, *owners = entry.split()
    problems = []
    if not path.startswith("/"):
        problems.append("anchor the path to the repo root with a leading /")
    if not (REPO_ROOT / path.lstrip("/")).exists():
        problems.append("the path doesn't exist")
    if not owners or not all(owner.startswith("@") for owner in owners):
        problems.append("name an @owner")
    return problems


def test_each_path_exists_and_names_an_owner():
    """Each listed path exists in the repo and names at least one @owner."""
    assert_no_problems(ENTRIES, entry_problems)
