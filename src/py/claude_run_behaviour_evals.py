"""Run each eval scenario tagged `behaviour: true` end to end, then have a separate grader judge its assertions.

Each scenario gets its own scratch git repo, built from its `setup:` keys, with no remote and only this repo's
skills and agents. Push, gh and web tools are blocked and MCP servers are dropped, so nothing leaves the machine.
A `confirm_reply` is sent by resuming the session. An agent's scenario with a `run:` block sends its self-contained
prompt straight to that agent in a bare repo, and checks Claude's text matches each `must_match` pattern and no
`must_not_match` pattern. The grader is a `claude -p --safe-mode` run that sees only the assertions, the transcript
and the repo's final state. Scenarios run in parallel. `CASE` runs only the scenarios it names, separated by commas.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml
from claude_evals_common import (
    SOURCE_DIR,
    build_repo,
    copy_components,
    grade,
    remove_project_folder,
    repo_state,
    run_claude,
    select_cases,
    transcript,
)

# Scenarios at once, kept low so parallel claude -p calls stay within plan rate limits
MAX_WORKERS = 4
# What a run can raise: a failed or timed-out command, or grader output that's missing or malformed
RUN_ERRORS = (subprocess.SubprocessError, OSError, ValueError, LookupError, TypeError)


def load_scenarios(source_dir):
    """Return every scenario tagged `behaviour: true`, from each evals.yaml under source_dir."""
    scenarios = []
    for path in sorted(source_dir.rglob("evals.yaml")):
        evals = yaml.safe_load(path.read_text())
        for scenario in evals["evals"]:
            if scenario.get("behaviour") is True:
                scenarios.append({**scenario, "agent": evals.get("agent_name")})
    return scenarios


def session_id_of(events):
    """Return the session ID from a run's events, or None."""
    return next((event["session_id"] for event in events if event.get("session_id")), None)


def claude_text(turns):
    """Return all of Claude's text blocks across the turns, joined by newlines."""
    blocks = []
    for _, events in turns:
        for event in events:
            if event.get("type") == "assistant":
                blocks += [b["text"] for b in event["message"].get("content", []) if b.get("type") == "text"]
    return "\n".join(blocks)


def pattern_results(patterns, text, must_match=True):
    """Check each pattern matches Claude's text, or doesn't when must_match is False, in the grader's result format."""
    verb = "matches" if must_match else "doesn't match"
    return [
        {
            "assertion": f"Claude's reply {verb} {pattern}",
            "pass": bool(re.search(pattern, text)) == must_match,
            "reason": "",
        }
        for pattern in patterns
    ]


def run_scenario(scenario, repo_dir):
    """Build, run and grade one scenario in repo_dir, returning (results, error), and delete its projects/ folder."""
    repo_dir.mkdir()
    direct = scenario.get("run") if scenario["agent"] else None
    try:
        build_repo(repo_dir, {} if direct else scenario.get("setup", {}))
    except ValueError as error:
        return [], str(error)
    copy_components(SOURCE_DIR, repo_dir)
    prompt = direct["prompt"] if direct else scenario["input"]["prompt"]
    turns = [(prompt, run_claude(prompt, repo_dir, agent=scenario["agent"] if direct else None))]
    reply = scenario.get("input", {}).get("confirm_reply")
    if reply:
        turns.append((reply, run_claude(reply, repo_dir, session_id_of(turns[0][1]))))
    remove_project_folder(turns[0][1], repo_dir.resolve())
    text, checks = claude_text(turns), direct or {}
    patterns = pattern_results(checks.get("must_match", []), text)
    patterns += pattern_results(checks.get("must_not_match", []), text, must_match=False)
    return patterns + grade(scenario["assertions"], transcript(turns), repo_state(repo_dir), repo_dir.parent), None


def run_safely(scenario, repo_dir):
    """Run one scenario, turning a crash, such as a timeout, into its error, so the others still finish and report."""
    try:
        return run_scenario(scenario, repo_dir)
    except RUN_ERRORS as error:
        # A timeout's message holds the whole command, prompt included, so cut it short
        return [], f"{type(error).__name__}: {str(error)[:200]}"


def main():
    """Run every tagged scenario, or those `CASE` names, print each assertion's verdict, and exit 1 if any failed."""
    if shutil.which("claude") is None:
        sys.exit("claude isn't on PATH - install Claude Code and log in first.")
    scenarios = select_cases(load_scenarios(SOURCE_DIR), os.environ.get("CASE", ""))
    failed = 0
    with (
        tempfile.TemporaryDirectory(prefix="behaviour_evals_") as scratch,
        ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool,
    ):
        # Claude sees the folder's path, so number it, since a scenario's name can give the expected answer away
        repo_dirs = [Path(scratch).resolve() / f"repo_{number}" for number in range(len(scenarios))]
        for scenario, (results, error) in zip(scenarios, pool.map(run_safely, scenarios, repo_dirs)):
            passed = not error and all(result["pass"] for result in results)
            failed += not passed
            print(f"{'PASS' if passed else 'FAIL'}  {scenario['name']}" + (f": {error}" if error else ""))
            for result in results:
                print(f"    {'ok ' if result['pass'] else 'NO '} {result['assertion']} - {result['reason']}")
    print(f"\n{len(scenarios) - failed} of {len(scenarios)} scenarios passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
