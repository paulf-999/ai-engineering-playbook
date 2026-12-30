"""Checks many files or examples in one test, naming every bad one in a single failure."""

from pathlib import Path

import yaml
from _paths import REPO_ROOT


def assert_no_problems(items, find_problems):
    """Fail with one line per item that has problems, so a single run names every bad file or example."""
    items = list(items)
    assert items, "found nothing to check"
    failures = []
    for item in items:
        try:
            problems = find_problems(item)
        # such as an unclosed '---' block or bad YAML, so name the item and check the rest
        except (ValueError, yaml.YAMLError) as error:
            problems = [f"couldn't be checked: {error!r}"]
        if problems:
            name = item.relative_to(REPO_ROOT).as_posix() if isinstance(item, Path) else item
            failures.append(f"{name}: " + "; ".join(problems))
    assert not failures, "\n" + "\n".join(failures)
