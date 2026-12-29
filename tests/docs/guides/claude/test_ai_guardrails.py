"""Tests that ai_guardrails/_all_guardrails.md links every hook, so a new hook can't be left off the page."""

import re

from _paths import REPO_ROOT

PAGE = REPO_ROOT / "docs" / "guides" / "claude" / "ai_guardrails" / "_all_guardrails.md"
HOOKS_DIR = REPO_ROOT / "src" / "claude" / "hooks"


def test_page_links_every_hook():
    """A hook missing from the page fails, naming each missing file."""
    links = set(re.findall(r"\]\(\.\./\.\./\.\./\.\./src/claude/hooks/([^)#]+)", PAGE.read_text()))
    hooks = {path.relative_to(HOOKS_DIR).as_posix() for path in HOOKS_DIR.rglob("*.sh")}
    missing = sorted(hooks - links)
    assert not missing, f"add these to {PAGE.name}: {missing}"
