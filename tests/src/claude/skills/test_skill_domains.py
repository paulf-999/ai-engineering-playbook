"""Checks every skill's name starts with a domain, as the naming standard asks."""

import yaml
from _paths import REPO_ROOT
from _problems import assert_no_problems

SKILLS = sorted((REPO_ROOT / "src" / "claude" / "skills").glob("*/*/SKILL.md"))
DOMAINS = ("claude-", "git-", "jira-", "confluence-")


def domain_problems(skill):
    """Return a problem if the skill's folder, or the name in its frontmatter, doesn't start with a domain."""
    frontmatter = yaml.safe_load(skill.read_text().split("---\n")[1])
    names = {skill.parent.name, frontmatter["name"]}
    return [f"start {name} with one of {DOMAINS}" for name in sorted(names) if not name.startswith(DOMAINS)]


def test_skill_names_start_with_a_domain():
    """Each skill's folder and frontmatter name start with a known domain, such as git-."""
    assert_no_problems(SKILLS, domain_problems)
