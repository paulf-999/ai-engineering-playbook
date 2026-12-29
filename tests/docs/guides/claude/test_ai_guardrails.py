"""Tests that the AI guardrails pages link every hook, and that the summary's counts match the ratings."""

import re
from collections import Counter

from _paths import REPO_ROOT

PAGE = REPO_ROOT / "docs" / "guides" / "claude" / "ai_guardrails" / "_all_guardrails.md"
GUIDE = PAGE.parent.with_suffix(".md")
HOOKS_DIR = REPO_ROOT / "src" / "claude" / "hooks"


def test_page_links_every_hook():
    """A hook missing from the page fails, naming each missing file."""
    links = set(re.findall(r"\]\(\.\./\.\./\.\./\.\./src/claude/hooks/([^)#]+)", PAGE.read_text()))
    hooks = {path.relative_to(HOOKS_DIR).as_posix() for path in HOOKS_DIR.rglob("*.sh")}
    missing = sorted(hooks - links)
    assert not missing, f"add these to {PAGE.name}: {missing}"


def test_summary_counts_match_the_ratings():
    """A verdict changed on the ratings page fails until the guide's summary is updated."""
    ratings = Counter(re.findall(r"^\| \d+ \|.*\| \S+ ([^|]+) \|$", PAGE.read_text(), re.MULTILINE))
    guide = GUIDE.read_text()
    needs_work = {verdict: int(count) for verdict, count in re.findall(r"\*\*([^*]+):\*\* (\d+) ", guide)}
    assert needs_work == {verdict: n for verdict, n in ratings.items() if not verdict.startswith("Keep")}
    totals = re.search(r"Of the (\d+) .*, (\d+) are .*, (\d+) stays .* (\d+) need work", guide).groups()
    expected = [ratings.total(), ratings["Keep"], ratings["Keep (protected)"], sum(needs_work.values())]
    assert [int(n) for n in totals] == expected
