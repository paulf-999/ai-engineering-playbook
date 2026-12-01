"""Checks markdown headings and opening bold labels use Title Case, as claude_writing_style.md sets out."""

import re
import subprocess

import pytest
from _paths import REPO_ROOT

# folders and files whose markdown the test checks
CHECKED_PATHS = ["src/claude", "CLAUDE.md", "docs"]
# fixed-case names that stay lowercase in a title
ALLOWLIST = {"dbt", "pytest", "gh", "jq", "npm", "pip", "ruff", "uv", "e.g.", "i.e.", "etc.", "vs."}
# Chicago small words: articles, coordinating conjunctions, "to", "as" and prepositions
SMALL_WORDS = {
    "a", "an", "the", "and", "but", "for", "or", "nor", "to", "as",
    "about", "above", "across", "after", "against", "along", "among", "around", "at", "before", "behind",
    "below", "beneath", "beside", "between", "beyond", "by", "down", "during", "except", "from", "in",
    "inside", "into", "like", "near", "of", "off", "on", "onto", "out", "outside", "over", "past", "per",
    "since", "than", "through", "throughout", "toward", "towards", "under", "until", "up", "upon", "via",
    "vs", "versus", "with", "within", "without",
}  # fmt: skip
# prefixes that can't stand alone, so the word after their hyphen stays lowercase, as in "Pre-commit"
PREFIXES = {"anti", "co", "de", "inter", "intra", "multi", "non", "post", "pre", "pro", "re", "semi", "sub", "un"}

# text a title keeps as written: code, link targets, placeholders, emoji shortcodes and URLs
FIXED_TEXT = re.compile(r"`[^`]*`|\]\([^)]*\)|<[^>]*>|:[a-z0-9_+-]+:|https?://\S+")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
EMOJI = r"(?:[^\x00-\x7F\w\s*\[\]`<>(]+|:[a-z0-9_+-]+:)"
# bold text opening a bullet, step or line; a blockquote is skipped, since quoted text keeps its source's case
BOLD_LABEL = re.compile(
    r"^\s*(?:(?:[-*+]|\d+[.)])\s+)?(?:\[[ xX]\]\s+)?(?:" + EMOJI + r"\s*)*\*\*(?!\s)((?:[^*]|\*(?!\*))+?)\*\*"
)
FENCE = re.compile(r"^\s*(```+|~~~+)\s*([\w-]*)")


def skill_and_agent_names():
    """Return the names of the repo's skills, agents and plugins, which stay lowercase in a title."""
    folders = [*REPO_ROOT.glob("src/claude/**/SKILL.md"), *REPO_ROOT.glob("src/claude/**/AGENT.md")]
    return {folder.parent.name for folder in folders} | {path.name for path in (REPO_ROOT / "plugins").iterdir()}


NAMES = ALLOWLIST | skill_and_agent_names()


def checked_files():
    """Return the tracked markdown files under CHECKED_PATHS."""
    output = subprocess.run(
        ["git", "ls-files", "--", *CHECKED_PATHS], cwd=REPO_ROOT, capture_output=True, text=True, check=True
    )
    return [path for path in output.stdout.splitlines() if path.endswith(".md")]


def titles(text):
    """Yield (line number, title) for each heading and opening bold label outside code and front matter.

    Fenced markdown blocks are checked too, since they hold templates Claude copies.
    """
    lines = text.split("\n")
    fence = None
    in_front_matter = lines[0].strip() == "---"
    in_comment = False
    for number, line in enumerate(lines, 1):
        if in_front_matter:
            in_front_matter = number == 1 or line.strip() != "---"
            continue
        match = FENCE.match(line)
        if match:
            if fence is None:
                fence = (match.group(1), match.group(2).lower() in ("markdown", "md"))
                continue
            if match.group(1)[0] == fence[0][0] and len(match.group(1)) >= len(fence[0]) and not match.group(2):
                fence = None
                continue
        if fence is not None and not fence[1]:
            continue
        if "<!--" in line and "-->" not in line:
            in_comment = True
        if in_comment:
            in_comment = "-->" not in line
            continue
        match = HEADING.match(line) or BOLD_LABEL.match(line)
        if match:
            yield number, match.group(1)


def lowercase_words(title):
    """Return the words in a title that Title Case would capitalise but are lowercase."""
    # code and other fixed text still count as words, so the word before trailing code isn't the last one
    words = [word.lstrip("([{\"'*_").rstrip("?.,!:;)]}\"'*_…") for word in FIXED_TEXT.sub(" `code` ", title).split()]
    words = [word for word in words if re.match(r"[A-Za-z`]", word)]
    wrong = []
    for position, word in enumerate(words):
        if word == "`code`" or word in NAMES or re.search(r"[./_@\\=0-9#~$%&+]", word):
            continue
        edge = position in (0, len(words) - 1)
        parts = word.split("-")
        if parts[0].islower() and (edge or parts[0] not in SMALL_WORDS):
            wrong.append(word)
        elif parts[0].lower() not in PREFIXES and any(part.islower() and part not in SMALL_WORDS for part in parts[1:]):
            wrong.append(word)
    return wrong


@pytest.mark.parametrize(
    ("title", "wrong"),
    [
        ("❓ What Is an ADR?", []),
        ("Read on Demand", []),
        ("Set Up the Hooks", []),
        ("Pre-commit and `make test` with dbt", []),
        ("What is an ADR?", ["is"]),
        ("Called by", ["by"]),
        ("Self-describing:", ["Self-describing"]),
        ("git-create-pr Implementation", []),
    ],
)
def test_lowercase_words_finds_sentence_case(title, wrong):
    """Lowercase words that Title Case would capitalise are found, and code, small words and names are left."""
    assert lowercase_words(title) == wrong


def test_titles_skips_code_front_matter_and_comments():
    """Headings and opening bold labels are found, and only markdown fences among code blocks are checked."""
    text = "\n".join(
        [
            "---",
            "name: x",
            "---",
            "# Heading",
            "- 🎯 **Label:** text",
            "```bash",
            "# comment",
            "```",
            "```markdown",
            "## Template Heading",
            "```",
            "<!--",
            "# hidden",
            "-->",
            "Text with **bold** mid-line",
        ]
    )
    assert list(titles(text)) == [(4, "Heading"), (5, "Label:"), (10, "Template Heading")]


def test_titles_skips_blockquotes():
    """Bold text in a blockquote isn't checked, since quoted text keeps its source's case."""
    assert list(titles("> **4. The biggest risk: overengineering**")) == []


def test_headings_and_bold_labels_use_title_case():
    """Every heading and opening bold label in CHECKED_PATHS is in Title Case."""
    failures = []
    for path in checked_files():
        text = (REPO_ROOT / path).read_text(encoding="utf-8")
        for number, title in titles(text):
            wrong = lowercase_words(title)
            if wrong:
                failures.append(f"{path}:{number}: {title!r} needs capitals on {wrong}")
    assert not failures, "Use Title Case in headings and bold labels:\n" + "\n".join(failures)
