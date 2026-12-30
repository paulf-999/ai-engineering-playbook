"""Tests that the AI guardrails ratings pages link every hook."""

import re

from _paths import REPO_ROOT

RATINGS_DIR = REPO_ROOT / "docs" / "guides" / "claude" / "ai_guardrails" / "_all_guardrails"
HOOKS_DIR = REPO_ROOT / "src" / "claude" / "hooks"


def read_ratings():
    """Return the text of every ratings page, joined together."""
    return "\n".join(path.read_text() for path in sorted(RATINGS_DIR.glob("*.md")))


def test_pages_link_every_hook():
    """A hook missing from the ratings pages fails, naming each missing file."""
    links = set(re.findall(r"\]\((?:\.\./){5}src/claude/hooks/([^)#]+)", read_ratings()))
    hooks = {path.relative_to(HOOKS_DIR).as_posix() for path in HOOKS_DIR.rglob("*.sh")}
    missing = sorted(hooks - links)
    assert not missing, f"add these to a page in {RATINGS_DIR.name}/: {missing}"
