"""Every scripted claude -p run sets a turn or time limit, so no unattended run can loop or overspend.

It reads the calls out of the shell and Python scripts in src/ and plugins/, so a new script is covered as soon as it's
added.
"""

import ast
import re

from _paths import REPO_ROOT
from _problems import assert_no_problems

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
    """Return each scripted claude -p call by file and number, as its source and the pattern of a limit."""
    calls = {}
    for path in sorted(path for folder in FOLDERS for path in folder.rglob("*") if path.suffix in {".sh", ".py"}):
        find, limit = (shell_calls, SHELL_LIMIT) if path.suffix == ".sh" else (python_calls, PYTHON_LIMIT)
        name = str(path.relative_to(REPO_ROOT))
        calls |= {f"{name}-{n}": (call, limit) for n, call in enumerate(find(path.read_text()))}
    return calls


CALLS = scripted_calls()


def test_both_kinds_of_call_are_found():
    """The scan finds shell and Python calls, so a pattern that stops matching can't pass by finding nothing."""
    limits = [limit for _, limit in CALLS.values()]
    assert SHELL_LIMIT in limits and PYTHON_LIMIT in limits, "no shell or no Python claude -p call was found"


def limit_problems(name):
    """Return a problem if the named claude -p call sets no turn or time limit."""
    call, limit = CALLS[name]
    return [] if limit.search(call) else [f"this claude -p run sets no turn or time limit:\n{call}"]


def test_every_scripted_run_sets_a_limit():
    """Each call passes --max-turns, or runs under a time limit."""
    assert_no_problems(CALLS, limit_problems)
