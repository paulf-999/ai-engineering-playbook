"""Tests that the AI guardrails pages link every hook, and that the needs-work page's counts match the ratings."""

import re
from collections import Counter

from _paths import REPO_ROOT

GUARDRAILS_DIR = REPO_ROOT / "docs" / "guides" / "claude" / "ai_guardrails"
RATINGS_DIR = GUARDRAILS_DIR / "_all_guardrails"
NEEDS_WORK = GUARDRAILS_DIR / "_needs_work.md"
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


def test_summary_counts_match_the_ratings():
    """A verdict changed on a ratings page fails until the needs-work page's summary is updated."""
    ratings = Counter(re.findall(r"^\| \d+ \|.*\| \S+ ([^|]+) \|$", read_ratings(), re.MULTILINE))
    summary = NEEDS_WORK.read_text()
    needs_work = {verdict: int(count) for verdict, count in re.findall(r"\*\*([^*]+):\*\* (\d+) ", summary)}
    expected_work = {verdict: n for verdict, n in ratings.items() if not verdict.startswith("Keep")}
    assert needs_work == expected_work, f"update the verdict bullets in {NEEDS_WORK.name}"
    totals = re.search(r"Of the (\d+) .*, (\d+) are .*, (\d+) stays? .* (\d+) need work", summary)
    assert totals, f"{NEEDS_WORK.name}: reword this test's pattern to match the 'Of the ...' sentence"
    expected = [ratings.total(), ratings["Keep"], ratings["Keep (protected)"], sum(needs_work.values())]
    assert [int(n) for n in totals.groups()] == expected, f"update the 'Of the ...' sentence in {NEEDS_WORK.name}"
