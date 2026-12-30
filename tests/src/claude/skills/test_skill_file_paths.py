"""Checks each references/ and scripts/ file a skill names is in its folder, so Claude never reads a dead path."""

import re

from _paths import REPO_ROOT
from _problems import assert_no_problems

SKILLS = sorted(path.parent for path in (REPO_ROOT / "src/claude/skills").glob("*/*/SKILL.md"))
# a path from the skill's root, bare or after ${CLAUDE_SKILL_DIR}/, but not inside another folder, such as a plugin's
SKILL_PATH = re.compile(r"(?:(?<![\w./}-])|(?<=\$\{CLAUDE_SKILL_DIR\}/))(?:references|scripts)/[\w-]+\.\w+")


def path_problems(skill):
    """Return a problem if the skill's Markdown names no references/ or scripts/ file, or one it doesn't have."""
    named = {path for doc in skill.rglob("*.md") for path in SKILL_PATH.findall(doc.read_text())}
    if not named:
        return ["names no references/ or scripts/ file, so check SKILL_PATH still matches its paths"]
    missing = sorted(path for path in named if not (skill / path).is_file())
    return [f"names files it doesn't have: {', '.join(missing)}"] if missing else []


def test_files_each_skill_names_exist():
    """Every references/ or scripts/ file named in a skill's Markdown exists, and each skill names at least one."""
    assert_no_problems(SKILLS, path_problems)
