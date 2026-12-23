"""Checks each references/ and scripts/ file a skill names is in its folder, so Claude never reads a dead path."""

import re

import pytest
from _paths import REPO_ROOT

SKILLS = sorted(path.parent for path in (REPO_ROOT / "src/claude/skills").glob("*/*/SKILL.md"))
# a path from the skill's root, bare or after ${CLAUDE_SKILL_DIR}/, but not inside another folder, such as a plugin's
SKILL_PATH = re.compile(r"(?:(?<![\w./}-])|(?<=\$\{CLAUDE_SKILL_DIR\}/))(?:references|scripts)/[\w-]+\.\w+")


@pytest.mark.parametrize("skill", SKILLS, ids=lambda skill: skill.name)
def test_files_a_skill_names_exist(skill):
    """Every references/ or scripts/ file named in a skill's Markdown exists, and each skill names at least one."""
    named = {path for doc in skill.rglob("*.md") for path in SKILL_PATH.findall(doc.read_text())}
    assert named, f"{skill.name} names no references/ or scripts/ file, so check SKILL_PATH still matches its paths"
    missing = sorted(path for path in named if not (skill / path).is_file())
    assert not missing, f"{skill.name} names files it doesn't have: {', '.join(missing)}"
