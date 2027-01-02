"""Tests for the kaizen nightly script, with claude, make and gh stubbed and a local bare repo as origin."""

import os
import subprocess
from pathlib import Path

import pytest
from _paths import SCRIPTS_DIR
from _stubs import write_stub

SCRIPT = SCRIPTS_DIR / "claude_run_kaizen_nightly.sh"
VERDICT = "kaizen_case (always_on/example.md): without 0/5, with 5/5, {} (p = 0.0040)"
# the stub claude edits the rule and prints the three lines the Unattended section asks for
CLAUDE_STUB = """#!/bin/bash
echo "$*" > "$STUB_LOG/claude_args"
[[ "$STUB_DRAFT" == fail ]] && exit 1
[[ "$STUB_DRAFT" == hang ]] && sleep 5
[[ "$STUB_DRAFT" == none ]] && { echo "CASE: none"; exit 0; }
RULE="${STUB_EDIT:-src/claude/rules/always_on/example.md}"
[[ "$STUB_DRAFT" == no_edit ]] || echo "${STUB_LINE:-- New rule.}" >> "$RULE"
printf 'CASE: %s\\nSUMMARY: write dates as YYYY-MM-DD\\n' "${STUB_CASE:-kaizen_case}"
echo "NOTES: feedback_a.md, feedback_b.md"
"""
MAKE_STUB = '#!/bin/bash\n[[ -n "$STUB_VERDICT" ]] || exit 1\necho "$STUB_VERDICT"\n'
GH_STUB = '#!/bin/bash\n[[ -z "$STUB_GH_FAIL" ]] || exit 1\necho "$*" >> "$STUB_LOG/gh_args"\n'


def _git(cwd, *args):
    """Run git quietly in cwd, failing the test on an error."""
    subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True)


def _make_env(tmp_path):
    """Build origin, a clone, a memory folder with 5 notes, and stubs, returning the script's environment."""
    origin, repo, stubs = tmp_path / "origin.git", tmp_path / "repo", tmp_path / "stubs"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(origin))
    _git(tmp_path, "clone", "-q", str(origin), str(repo))
    (repo / "src/claude/rules/always_on").mkdir(parents=True)
    (repo / "src/claude/rules/always_on/example.md").write_text("# Example\n")
    _git(repo, "add", ".")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "init")
    _git(repo, "push", "-q", "origin", "main")
    memory = tmp_path / "memory"
    memory.mkdir()
    for n in range(5):
        (memory / f"feedback_{n}.md").write_text("note\n")
    stubs.mkdir()
    for name, text in {"claude": CLAUDE_STUB, "make": MAKE_STUB, "gh": GH_STUB}.items():
        write_stub(stubs / name, text)
    return {
        **os.environ,
        "PATH": f"{stubs}:{os.environ['PATH']}",
        "CLAUDE_CONFIG_DIR": str(tmp_path / "config"),
        "KAIZEN_REPO": str(repo),
        "KAIZEN_MEMORY_DIR": str(memory),
        "STUB_LOG": str(stubs),
        "STUB_DRAFT": "edit",
        "STUB_VERDICT": VERDICT.format("helps"),
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@t",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@t",
    }


def _run(env, **overrides):
    """Run the script, returning the last nightly.log line."""
    subprocess.run([str(SCRIPT)], env={**env, **overrides}, capture_output=True, text=True, check=False)
    return _read(env, "nightly.log").splitlines()[-1]


def _read(env, name):
    """Return a _skill_data/claude_kaizen file's text, or "" when it's missing."""
    path = Path(env["CLAUDE_CONFIG_DIR"]) / "_skill_data" / "claude_kaizen" / name
    return path.read_text() if path.exists() else ""


def _stub_log(env, name):
    """Return the path a stub logs its arguments to."""
    return Path(env["STUB_LOG"]) / name


def _worktrees(env):
    """Return how many worktrees the clone has, counting its own."""
    out = subprocess.run(["git", "-C", env["KAIZEN_REPO"], "worktree", "list"], capture_output=True, text=True)
    return len(out.stdout.splitlines())


# --- verdict tests ---


def test_helps_opens_one_draft_pr(tmp_path):
    """A helps verdict pushes a branch and opens one draft PR, then cleans up its worktree."""
    env = _make_env(tmp_path)
    assert "result=helps" in _run(env)
    [pr] = _stub_log(env, "gh_args").read_text().splitlines()
    assert "pr create --draft" in pr and "WIP" not in pr, "one draft PR, with no WIP prefix"
    branches = subprocess.run(["git", "-C", env["KAIZEN_REPO"], "ls-remote", "--heads", "origin"], capture_output=True)
    assert b"feature/kaizen_rule_" in branches.stdout, "the rule's branch should be pushed"
    assert "kept=1" in _read(env, "runs.log")
    assert _worktrees(env) == 1, "the scratch worktree should be removed"


@pytest.mark.parametrize(("verdict", "rejected"), [("no effect", True), ("hurts", True), ("inconclusive", False)])
def test_other_verdicts_open_no_pr(tmp_path, verdict, rejected):
    """Any other verdict opens no PR, and only no effect or hurts logs a rejection."""
    env = _make_env(tmp_path)
    assert f"result={verdict.replace(' ', '_')}" in _run(env, STUB_VERDICT=VERDICT.format(verdict))
    assert not _stub_log(env, "gh_args").exists(), "no PR on a verdict other than helps"
    assert ("write dates as YYYY-MM-DD" in _read(env, "rejections.md")) == rejected
    assert "kept=0" in _read(env, "runs.log")
    assert _worktrees(env) == 1


@pytest.mark.parametrize(
    ("overrides", "result"),
    [
        ({"STUB_DRAFT": "fail"}, "draft_failed"),
        ({"STUB_CASE": "Bad-Name"}, "bad_case_name"),
        ({"STUB_DRAFT": "no_edit"}, "no_edits"),
        ({"STUB_EDIT": "README.md"}, "unexpected_edits"),
        # the eval run itself fails, then one that runs but prints no verdict
        ({"STUB_VERDICT": ""}, "eval_failed"),
        ({"STUB_VERDICT": "no verdict line here"}, "eval_failed"),
        ({"STUB_GH_FAIL": "1"}, "pr_failed"),
        ({"STUB_LINE": "- Ask jane@example.invalid first."}, "leak_suspected"),
        # a leak in a file the draft creates, which a plain git diff wouldn't show
        (
            {"STUB_LINE": "- Ask jane@example.invalid first.", "STUB_EDIT": "src/claude/rules/always_on/new.md"},
            "leak_suspected",
        ),
        ({"STUB_DRAFT": "hang", "KAIZEN_DRAFT_SECONDS": "1"}, "timed_out"),
    ],
)
def test_each_failure_logs_its_own_result(tmp_path, overrides, result):
    """Each failure path writes its own nightly.log result, opens no PR and records no rejection."""
    env = _make_env(tmp_path)
    assert f"result={result}" in _run(env, **overrides)
    assert not _stub_log(env, "gh_args").exists(), "no PR should be opened after a failure"
    assert not _read(env, "rejections.md"), "a failure isn't a verdict, so it shouldn't be recorded as a rejection"
    assert _worktrees(env) == 1, "the scratch worktree should be removed"


# --- draft tests ---


def test_no_candidate_counts_as_a_run(tmp_path):
    """When the draft finds no candidate, the run still resets the notes count, so it isn't retried nightly."""
    env = _make_env(tmp_path)
    assert "result=no_candidate" in _run(env, STUB_DRAFT="none")
    assert "proposed=0" in _read(env, "runs.log")


# --- early exit tests ---


def test_logs_still_at_the_old_place_stop_the_run(tmp_path):
    """With logs only in _claude_kaizen/, it says to install first, and creates nothing that would stop the move."""
    env = _make_env(tmp_path)
    config = Path(env["CLAUDE_CONFIG_DIR"])
    (config / "_claude_kaizen").mkdir(parents=True)
    result = subprocess.run([str(SCRIPT)], env=env, capture_output=True, text=True, check=False)
    assert result.returncode == 1 and "Run make install first" in result.stdout, result.stdout + result.stderr
    assert not (config / "_skill_data").exists(), "the new folder should be left for the install to create"


def test_a_missing_notes_folder_is_logged(tmp_path):
    """A missing notes folder logs its own result, rather than failing the note count."""
    env = _make_env(tmp_path)
    assert "result=no_notes_folder" in _run(env, KAIZEN_MEMORY_DIR=str(tmp_path / "absent"))


def test_under_five_notes_exits_before_drafting(tmp_path):
    """Fewer than 5 new notes exits without calling claude."""
    env = _make_env(tmp_path)
    (Path(env["KAIZEN_MEMORY_DIR"]) / "feedback_0.md").unlink()
    assert "result=too_few_notes notes=4" in _run(env)
    assert not _stub_log(env, "claude_args").exists()


def test_a_second_start_the_same_day_exits(tmp_path):
    """The day's lock stops a second start, even after the first has finished."""
    env = _make_env(tmp_path)
    _run(env, STUB_VERDICT=VERDICT.format("inconclusive"))
    assert "result=already_ran" in _run(env)


def test_claude_gets_only_read_and_edit_tools(tmp_path):
    """The draft gets four tools, edits to rules only and no connectors, on a copy of the notes, not the real folder."""
    env = _make_env(tmp_path)
    _run(env)
    args = _stub_log(env, "claude_args").read_text()
    assert "--tools Read,Glob,Grep,Edit --allowedTools Edit(/src/claude/rules/**) " in args
    assert "--strict-mcp-config" in args, "connectors should be dropped"
    assert "--permission-mode default" in args, "a user's own default mode, such as plan, would stop every edit"
    assert "/notes " in args and "--add-dir=" in args, "a space instead of = makes claude read the prompt as a folder"
    assert "--max-turns 30" in args, "the unattended draft should have a turn cap"
    assert env["KAIZEN_MEMORY_DIR"] not in args, "the draft mustn't get edit access to the real notes"
    assert "Unattended" in args, "the prompt should point at the skill's Unattended section"
