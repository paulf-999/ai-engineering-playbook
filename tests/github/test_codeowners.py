"""Tests that every path in .github/CODEOWNERS exists and names an owner, so a rename can't orphan a high-risk path."""

import pytest
from _paths import REPO_ROOT

CODEOWNERS_PATH = REPO_ROOT / ".github" / "CODEOWNERS"
# each non-comment, non-blank line is a path followed by its owners
ENTRIES = [
    line.split()
    for line in (CODEOWNERS_PATH.read_text().splitlines() if CODEOWNERS_PATH.exists() else [])
    if line.strip() and not line.lstrip().startswith("#")
]


def test_it_lists_at_least_one_path():
    """The file exists and lists paths, so the tests below have something to check."""
    assert ENTRIES, f"{CODEOWNERS_PATH} is missing or lists no paths"


@pytest.mark.parametrize("entry", ENTRIES, ids=[entry[0] for entry in ENTRIES])
def test_each_path_exists_and_names_an_owner(entry):
    """Each listed path exists in the repo and names at least one @owner."""
    path, *owners = entry
    assert path.startswith("/"), f"{path} should be anchored to the repo root with a leading /"
    assert (REPO_ROOT / path.lstrip("/")).exists(), f"{path} doesn't exist"
    assert owners and all(owner.startswith("@") for owner in owners), f"{path} names no @owner"
