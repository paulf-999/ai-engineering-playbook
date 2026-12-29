"""Every scripted claude -p run sets a turn or time limit, so no unattended run can loop or overspend.

It reads the calls out of the shell and Python scripts in src/ and plugins/, so a new script is covered as soon as it's
added.
"""

import ast
import re

import pytest
from _paths import REPO_ROOT

FOLDERS = [REPO_ROOT / "src", REPO_ROOT / "plugins"]
SHELL_LIMIT = re.compile(r"--max-turns|\balarm\b|\btimeout \d")
PYTHON_LIMIT = re.compile(r"--max-turns|\btimeout=")


def shell_calls(text):
    """Return each command that runs claude -p, with its continued lines joined and comments left out."""
    code = re.sub(r"^\s*#.*$", "", text, flags=re.M).replace("\\\n", " ")
    return [line for line in code.splitlines() if re.search(r"\bclaude\b.*\s(-p|--print)\b", line)]


def python_calls(text):
    """Return the source of each function, or other top-level statement, that holds a claude -p command."""
    tree = ast.parse(text)
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)]
    others = [node for node in tree.body if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef)]
    sources = [ast.get_source_segment(text, node) for node in functions + others]
    return [source for source in sources if re.search(r"""["']claude["'],\s*["'](-p|--print)["']""", source)]


def scripted_calls():
    """Return a test case for each scripted claude -p call, as its source and the pattern of a limit."""
    cases = []
    for path in sorted(path for folder in FOLDERS for path in folder.rglob("*") if path.suffix in {".sh", ".py"}):
        find, limit = (shell_calls, SHELL_LIMIT) if path.suffix == ".sh" else (python_calls, PYTHON_LIMIT)
        name = str(path.relative_to(REPO_ROOT))
        cases += [pytest.param(call, limit, id=f"{name}-{n}") for n, call in enumerate(find(path.read_text()))]
    return cases


CALLS = scripted_calls()


def test_both_kinds_of_call_are_found():
    """The scan finds shell and Python calls, so a pattern that stops matching can't pass by finding nothing."""
    limits = [case.values[1] for case in CALLS]
    assert SHELL_LIMIT in limits and PYTHON_LIMIT in limits, "no shell or no Python claude -p call was found"


@pytest.mark.parametrize(("call", "limit"), CALLS)
def test_every_scripted_run_sets_a_limit(call, limit):
    """Each call passes --max-turns, or runs under a time limit."""
    assert limit.search(call), f"this claude -p run sets no turn or time limit:\n{call}"
