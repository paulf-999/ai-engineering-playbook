"""Tests for the done checks hook, which sends Claude back up to 3 times to run the repo's checks after files change."""

import json
import os
import re
import subprocess

import pytest
from _paths import REPO_ROOT

HOOK = REPO_ROOT / "src" / "claude" / "hooks" / "ai_sdlc_workflow" / "hook_enforcement_done_checks.sh"
# exit code 2 is how a Stop hook tells Claude Code to keep going and show stderr to Claude
BLOCKED = 2
# when the first call in a test's transcript starts, 2001-09-09T02:00:00Z, in seconds since 1970
CALLS_START = 1000000800
GIT_ENV = {
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_AUTHOR_NAME": "Test",
    "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "Test",
    "GIT_COMMITTER_EMAIL": "test@example.com",
}


@pytest.fixture
def repo(tmp_path):
    """Return a git repo with one committed file, and a CLAUDE.md naming its done checks."""
    path = tmp_path / "repo"
    path.mkdir()
    env = {**os.environ, **GIT_ENV}
    subprocess.run(["git", "init", "-q"], cwd=path, env=env, check=True)
    (path / "app.py").write_text("print('hi')\n")
    (path / "CLAUDE.md").write_text("Done means `make test` passes.\n")
    subprocess.run(["git", "add", "app.py", "CLAUDE.md"], cwd=path, env=env, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=path, env=env, check=True)
    return path


@pytest.fixture
def worktree(repo):
    """Return a second worktree of repo, inside it as Claude Code makes them, with app.py changed."""
    path = repo / ".claude" / "worktrees" / "other"
    subprocess.run(["git", "worktree", "add", "-q", str(path)], cwd=repo, env={**os.environ, **GIT_ENV}, check=True)
    (path / "app.py").write_text("print('changed')\n")
    return path


def commit(repo, message, **env):
    """Commit every change in repo, with any extra environment variables, such as git's dates."""
    env = {**os.environ, **GIT_ENV, **env}
    subprocess.run(["git", "add", "-A"], cwd=repo, env=env, check=True)
    subprocess.run(["git", "commit", "-q", "-m", message], cwd=repo, env=env, check=True)


def write_transcript(tmp_path, *calls, failed=(), started=None, cwd=None):
    """Write a session transcript of an Edit call per path and a Bash call per string or input, and return its path.

    An input with no command is a Read call's.

    A Bash call listed in failed gets an error result, and started is the session's first timestamp. Call number n runs
    for 5 seconds from 10 * n seconds after CALLS_START, and a file an Edit call names is dated 3 seconds into it.
    """
    path = tmp_path / "transcript.jsonl"
    lines = [{"type": "user", "message": {"content": "change the app"}}]
    if started:
        lines[0]["timestamp"] = started
    for number, call_for in enumerate(calls):
        if isinstance(call_for, str):
            call = {"type": "tool_use", "name": "Bash", "input": {"command": call_for}}
        elif isinstance(call_for, dict):
            call = {"type": "tool_use", "name": "Bash" if "command" in call_for else "Read", "input": call_for}
        else:
            call = {"type": "tool_use", "name": "Edit", "input": {"file_path": str(call_for)}}
            # date the file to when this call edited it, unless the test has already given it an older date
            if call_for.exists() and call_for.stat().st_mtime > CALLS_START:
                os.utime(call_for, (CALLS_START + 10 * number + 3,) * 2)
        call["id"] = f"call_{number}"
        times = [f"2001-09-09T02:00:{10 * number + seconds:02}.500Z" for seconds in (0, 5)]
        folder = str(cwd or tmp_path / "repo")
        lines.append({"type": "assistant", "timestamp": times[0], "cwd": folder, "message": {"content": [call]}})
        outcome = {"type": "tool_result", "tool_use_id": call["id"], "is_error": call_for in failed}
        lines.append({"type": "user", "timestamp": times[1], "message": {"content": [outcome]}})
    path.write_text("".join(json.dumps(line) + "\n" for line in lines))
    return path


def run_hook(tmp_path, cwd, active=False, session="s1", transcript=None):
    """Run the hook as Claude Code would at a Stop, keeping its state under tmp_path."""
    fields = {"hook_event_name": "Stop", "session_id": session, "cwd": str(cwd), "stop_hook_active": active}
    if transcript:
        fields["transcript_path"] = str(transcript)
    payload = json.dumps(fields)
    env = {**os.environ, **GIT_ENV, "TMPDIR": str(tmp_path / "state")}
    return subprocess.run(
        ["bash", str(HOOK)], input=payload, env=env, capture_output=True, text=True, check=False, timeout=10
    )


def stop_until_allowed(tmp_path, cwd, transcript=None):
    """Stop again and again in one turn, as Claude would without fixing anything, and return each result."""
    results = [run_hook(tmp_path, cwd, transcript=transcript)]
    while results[-1].returncode == BLOCKED and len(results) < 10:
        results.append(run_hook(tmp_path, cwd, active=True, transcript=transcript))
    return results


def test_a_stop_after_changes_is_blocked_with_the_reason(tmp_path, repo):
    """A stop with uncommitted changes to tracked files exits 2 and points Claude to the repo's done checks."""
    (repo / "app.py").write_text("print('changed')\n")
    result = run_hook(tmp_path, repo)
    assert result.returncode == BLOCKED, f"the stop should be blocked:\n{result.stderr}"
    assert "CLAUDE.md" in result.stderr, "the reason should point to the checks CLAUDE.md names"


def test_markdown_edits_dont_ask_for_checks(tmp_path, repo):
    """A new or changed markdown file alone allows the stop, and so does one edited after the code's checks passed."""
    (repo / "CLAUDE.md").write_text("Done means `make test` passes. Edited.\n")
    (repo / "notes.md").write_text("notes\n")
    assert run_hook(tmp_path, repo).returncode == 0, "markdown alone shouldn't ask for the checks"
    (repo / "app.py").write_text("print('changed')\n")
    transcript = write_transcript(tmp_path, repo / "app.py", repo / "notes.md")
    result = run_hook(tmp_path, repo, transcript=transcript)
    assert result.returncode == BLOCKED, "code changed with markdown should still ask"
    assert "changed: app.py\n" in result.stderr, "the reason should name only the file that triggered it"
    transcript = write_transcript(tmp_path, repo / "app.py", "make test", repo / "notes.md")
    assert run_hook(tmp_path, repo, transcript=transcript).returncode == 0, "passed checks should still count"


def test_a_long_list_of_changed_files_is_cut_short(tmp_path, repo):
    """With more than 3 changed files, the reason names 3 and counts the rest."""
    for name in "abcde":
        (repo / f"{name}.py").write_text("new\n")
    assert "changed: a.py, b.py, c.py and 2 more\n" in run_hook(tmp_path, repo).stderr


@pytest.mark.parametrize("where", ["root", ".claude"])
def test_a_repo_without_a_claude_md_is_left_alone_unless_one_is_added(tmp_path, repo, where):
    """With CLAUDE.md removed, a stop after changes is allowed, and one in .claude/ counts like one at the root."""
    (repo / "CLAUDE.md").unlink()
    (repo / "app.py").write_text("print('changed')\n")
    assert run_hook(tmp_path, repo).returncode == 0, "a repo with no CLAUDE.md shouldn't be blocked"
    placed = repo / "CLAUDE.md" if where == "root" else repo / ".claude" / "CLAUDE.md"
    placed.parent.mkdir(exist_ok=True)
    placed.write_text("Done means `make test` passes.\n")
    assert run_hook(tmp_path, repo).returncode == BLOCKED, f"a CLAUDE.md in {where} should turn the hook on"


def test_a_fourth_stop_in_a_turn_is_allowed_with_a_note(tmp_path, repo):
    """Claude is sent back 3 times, then finishes with a note to the user, and isn't asked about that change again."""
    (repo / "app.py").write_text("print('changed')\n")
    results = stop_until_allowed(tmp_path, repo)
    assert [result.returncode for result in results] == [BLOCKED] * 3 + [0], "only the 4th stop should be allowed"
    assert str(repo) in json.loads(results[-1].stdout)["systemMessage"], "the note should name the unchecked folder"
    result = run_hook(tmp_path, repo)
    assert (result.returncode, result.stdout) == (0, ""), "a later turn shouldn't ask about the same change"


def test_edits_made_after_being_sent_back_dont_restart_the_count(tmp_path, repo):
    """Changing the file before each stop in a turn still ends at the 4th, but the next turn's change starts afresh."""
    codes = []
    for number in range(4):
        (repo / "app.py").write_text(f"print({number})\n")
        codes.append(run_hook(tmp_path, repo, active=number > 0).returncode)
    assert codes == [BLOCKED] * 3 + [0], "an edit shouldn't reset the count within a turn"
    (repo / "app.py").write_text("print('next turn')\n")
    assert run_hook(tmp_path, repo).returncode == BLOCKED, "a new turn's change should be asked about"


def test_a_further_change_is_blocked_again(tmp_path, repo):
    """A stop after another edit to the same file is blocked again."""
    (repo / "app.py").write_text("print('changed')\n")
    run_hook(tmp_path, repo)
    (repo / "app.py").write_text("print('changed again')\n")
    result = run_hook(tmp_path, repo)
    assert result.returncode == BLOCKED, f"a further change should be blocked:\n{result.stderr}"


@pytest.mark.parametrize("call", ["edit_elsewhere", "read_it"])
def test_changes_this_session_didnt_make_are_left_alone(tmp_path, repo, call):
    """With a transcript showing no edit to a changed file, or only a Read of it, the stop is allowed."""
    (repo / "app.py").write_text("print('changed elsewhere')\n")
    made = {"edit_elsewhere": tmp_path / "elsewhere.py", "read_it": {"file_path": str(repo / "app.py")}}[call]
    result = run_hook(tmp_path, repo, transcript=write_transcript(tmp_path, made))
    assert result.returncode == 0, f"another session's change shouldn't block this one:\n{result.stderr}"


@pytest.mark.parametrize(("order", "expected"), [("edit_then_check", 0), ("check_then_edit", BLOCKED)])
def test_checks_run_after_the_last_edit_are_not_asked_for_again(tmp_path, repo, order, expected):
    """A CLAUDE.md command run after the session's last edit allows the stop, but one run before an edit doesn't."""
    (repo / "app.py").write_text("print('changed')\n")
    calls = [repo / "app.py", "make test"]
    if order == "check_then_edit":
        calls.reverse()
    result = run_hook(tmp_path, repo, transcript=write_transcript(tmp_path, *calls))
    assert result.returncode == expected, f"{order} should exit {expected}:\n{result.stderr}"


@pytest.mark.parametrize(
    ("calls", "edited_by", "expected"),
    [
        (["sed -i s/hi/bye/ app.py"], 0, BLOCKED),
        (["sed -i s/hi/bye/ {repo}/app.py"], 0, BLOCKED),
        (["sed -i s/hi/bye/ app.py", "make test"], 0, 0),
        (["sed -i s/hi/bye/ app.py && make test"], 0, 0),
        (["make test", "sed -i s/hi/bye/ ./app.py"], 1, BLOCKED),
        (["sed -i s/hi/bye/ app.py", "make test", "git add app.py && git commit -m bye"], 0, 0),
        (["sed -i s/hi/bye/ app.py", "make test", "git add app.py", "git pull"], 3, BLOCKED),
        (["make test", "cat app.py"], 3, BLOCKED),
        (["cat app.py"], 3, BLOCKED),
        (["cat app.py"], -1, 0),
        (["cat my_app.py lib/app.py app.py.bak"], 0, BLOCKED),
    ],
    ids=[
        "no_check",
        "absolute_path",
        "then_checked",
        "checked_in_the_same_call",
        "after_the_check",
        "committed_after_the_check",
        "pulled_after_the_check",
        "changed_after_the_check",
        "read_and_changed_this_session",
        "read_but_changed_before_the_session",
        "another_file_with_the_same_name",
    ],
)
def test_a_file_a_shell_command_names_counts_as_edited(tmp_path, repo, calls, edited_by, expected):
    """A changed file whose name a Bash call contains needs a check, and a new one if it changes after that check."""
    (repo / "app.py").write_text("print('bye')\n")
    edited_at = CALLS_START + 10 * edited_by + 3
    os.utime(repo / "app.py", (edited_at, edited_at))
    transcript = write_transcript(tmp_path, *[call.format(repo=repo) for call in calls])
    result = run_hook(tmp_path, repo, transcript=transcript)
    assert result.returncode == expected, f"{calls} should exit {expected}:\n{result.stderr}"


@pytest.mark.parametrize("call", ["rm app.py", "git mv app.py main.py"])
def test_an_old_modified_time_doesnt_hide_a_real_change(tmp_path, repo, call):
    """A file deleted or renamed needs a check, even if its time predates the session."""
    os.utime(repo / "app.py", (CALLS_START - 60, CALLS_START - 60))
    subprocess.run(call.split(), cwd=repo, check=True)
    result = run_hook(tmp_path, repo, transcript=write_transcript(tmp_path, call))
    assert result.returncode == BLOCKED, f"{call} should be blocked:\n{result.stderr}"


def test_work_committed_this_session_is_blocked(tmp_path, repo):
    """Work the session has committed still sends Claude back, but a commit from before it started doesn't."""
    git_dir = repo / ".git/logs/HEAD"
    # date the first commit's reflog entry an hour before the session, and leave the next one at the present
    git_dir.write_text(re.sub(r"> \d+ ", "> 1000000000 ", git_dir.read_text()))
    transcript = write_transcript(tmp_path, repo / "app.py", started="2001-09-09T02:46:40.123Z")
    assert run_hook(tmp_path, repo, transcript=transcript).returncode == 0, "nothing has changed since the start"
    (repo / "app.py").write_text("print('changed')\n")
    commit(repo, "change the app")
    result = run_hook(tmp_path, repo, transcript=transcript)
    assert result.returncode == BLOCKED, f"committed work should be blocked:\n{result.stderr}"


def test_work_pulled_from_the_remotes_main_is_not_asked_about(tmp_path, repo):
    """A file the session read before pulling a merged change to it is left alone, but its own later commit isn't."""
    (repo / "app.py").write_text("print('merged')\n")
    commit(repo, "merged elsewhere")
    subprocess.run(["git", "update-ref", "refs/remotes/origin/HEAD", "HEAD"], cwd=repo, check=True)
    transcript = write_transcript(tmp_path, "cat app.py", started="2001-09-09T02:46:40Z")
    assert run_hook(tmp_path, repo, transcript=transcript).returncode == 0, "the change came from the remote's main"
    (repo / "app.py").write_text("print('changed')\n")
    commit(repo, "change the app")
    assert run_hook(tmp_path, repo, transcript=transcript).returncode == BLOCKED, "this commit isn't on the remote"


def test_a_new_file_is_blocked_and_committing_it_starts_nothing_new(tmp_path, repo):
    """An untracked file the session made sends Claude back, and committing it unchanged doesn't do so again."""
    (repo / "new.py").write_text("print('new')\n")
    transcript = write_transcript(tmp_path, repo / "new.py", started="2001-09-09T02:00:00Z")
    assert stop_until_allowed(tmp_path, repo, transcript)[0].returncode == BLOCKED, "a new file should be blocked"
    commit(repo, "add a file")
    assert run_hook(tmp_path, repo, transcript=transcript).returncode == 0, "committing it changes nothing to check"


@pytest.mark.parametrize(
    ("runs", "failed", "expected"),
    [
        (["make test"], ["make test"], BLOCKED),
        (["make test", "pre-commit run --all-files"], ["make test"], BLOCKED),
        (["make test"], [], BLOCKED),
        (["make test", "pre-commit run --all-files"], [], 0),
        (["pre-commit run --all-files", "make test", "make test -j1"], ["make test"], 0),
        (["pre-commit run --all-files", "make test", "make test -j1"], ["make test -j1"], BLOCKED),
        ([{"command": "make test", "run_in_background": True}], [], BLOCKED),
    ],
    ids=[
        "failed",
        "another_check_passed",
        "one_skipped",
        "both_passed",
        "passed_on_a_rerun",
        "failed_on_a_rerun",
        "still_in_the_background",
    ],
)
def test_a_failed_or_skipped_check_is_blocked_until_all_pass(tmp_path, repo, runs, failed, expected):
    """Every check Done means names must pass on its latest run, or Claude is sent back."""
    (repo / "CLAUDE.md").write_text("Done means `make test` and `pre-commit run --all-files` pass.\n")
    (repo / "app.py").write_text("print('changed')\n")
    transcript = write_transcript(tmp_path, repo / "app.py", *runs, failed=failed)
    result = run_hook(tmp_path, repo, transcript=transcript)
    assert result.returncode == expected, f"{runs} with {failed} failing should exit {expected}:\n{result.stderr}"


@pytest.mark.parametrize(
    ("command", "expected"),
    [
        ("make test 2>&1 | tail -1", BLOCKED),
        ("(make test; git status) |& tail -1", BLOCKED),
        ("make test | tail -1; echo 'set -o pipefail'", BLOCKED),
        ("make test | tail -1; set -o pipefail", BLOCKED),
        ("make test | tail -1 && echo pipefail", BLOCKED),
        ("set -o pipefail; make test 2>&1 | tail -1 && git status", 0),
        ("set -euo pipefail\nmake test | tail -1", 0),
        ("git status | head -1; make test", 0),
        ("make test; git status", BLOCKED),
        ("make test\ngit status", BLOCKED),
        ("make test || true", BLOCKED),
        ("make test &", BLOCKED),
        ("make test && git status; git log", BLOCKED),
        ("(make test); git status", BLOCKED),
        ("make test; (git status)", BLOCKED),
        ("make test || (echo failed)", BLOCKED),
        ("make test; git status; make test", 0),
        ('make test; echo "make test: $?"', BLOCKED),
        ("make test > out.log 2>&1 && git status", 0),
        ("make test &> out.log;\n", 0),
        ("make test \\\n  && git status &&\n  git log", 0),
        ("make test && echo $(git status; git log)", BLOCKED),
        ("make test && git commit -m \"$(cat <<'EOF'\nfix: a; b\nEOF\n)\"", 0),
        ("make test; git commit -m 'fix: a'", BLOCKED),
        ('grep "make test" README.md', BLOCKED),
        ("grep -rn make test .", BLOCKED),
        ("cat > notes.md <<'EOF'\nmake test\nEOF", BLOCKED),
        ("make test-unit", BLOCKED),
        ("cat > notes.md <<'EOF'\nit's done\nEOF\nmake test", 0),
        ("cd sub && CI=1 make test", 0),
        ("timeout -s KILL 60 /usr/bin/make test", BLOCKED),
        ("env CI=1 uv run make test", BLOCKED),
    ],
)
def test_a_check_counts_only_if_it_ran_and_nothing_can_hide_its_failure(tmp_path, repo, command, expected):
    """A check a pipe or later command could hide, that is only mentioned or is in a wrapper still sends Claude back."""
    (repo / "app.py").write_text("print('changed')\n")
    result = run_hook(tmp_path, repo, transcript=write_transcript(tmp_path, repo / "app.py", command))
    assert result.returncode == expected, f"{command} should exit {expected}:\n{result.stderr}"
    assert expected == 0 or "set -o pipefail" in result.stderr, "the reason should say how to pipe a check"


def test_work_already_checked_is_not_asked_about_after_an_edit_elsewhere(tmp_path, repo):
    """Once a stop has seen the checks pass, editing a file outside the repo doesn't send Claude back for them."""
    (repo / "CLAUDE.md").write_text("Done means `make test` passes.\n")
    (repo / "app.py").write_text("print('changed')\n")
    calls = [repo / "app.py", "make test"]
    assert run_hook(tmp_path, repo, transcript=write_transcript(tmp_path, *calls)).returncode == 0
    transcript = write_transcript(tmp_path, *calls, tmp_path / "note.md")
    assert run_hook(tmp_path, repo, transcript=transcript).returncode == 0, "the repo's files haven't changed since"


def test_only_the_done_means_commands_count_as_checks(tmp_path, repo):
    """Another command CLAUDE.md names, such as its install step, doesn't count as the checks having run."""
    (repo / "CLAUDE.md").write_text("Install with `make deps`.\n\nDone means `make test` passes.\n")
    (repo / "app.py").write_text("print('changed')\n")
    calls = [repo / "app.py", "make deps"]
    result = run_hook(tmp_path, repo, transcript=write_transcript(tmp_path, *calls))
    assert result.returncode == BLOCKED, f"running only make deps shouldn't allow the stop:\n{result.stderr}"


def test_a_one_word_name_on_the_done_means_line_is_skipped(tmp_path, repo):
    """A one-word name, which may be a file, isn't needed as a check, and the longer command after it still is."""
    (repo / "CLAUDE.md").write_text("Done means `pytest` and `make lint` pass.\n")
    (repo / "app.py").write_text("print('changed')\n")
    transcript = write_transcript(tmp_path, repo / "app.py", "make lint")
    assert run_hook(tmp_path, repo, transcript=transcript).returncode == 0, "make lint is the only check it can ask for"
    transcript = write_transcript(tmp_path, repo / "app.py", "pytest")
    result = run_hook(tmp_path, repo, session="s2", transcript=transcript)
    assert result.returncode == BLOCKED, "make lint didn't run"


@pytest.mark.parametrize(
    ("folder", "calls", "expected"),
    [
        ("repo", ["edit"], BLOCKED),
        ("repo", ["edit", "make test"], BLOCKED),
        ("worktree", ["edit", "make test"], 0),
        ("repo", ["edit", "cd {worktree} && make test"], 0),
        ("repo", ["edit", "cd .claude/worktrees/other/lib/.. && make test"], 0),
        ("repo", ["edit", 'R={repo}; W="$R/.claude/worktrees/other"\ncd "$W" && make test'], 0),
        ("repo", ["edit", "W={repo}/.claude/worktrees; cd $W/other && make test"], 0),
        ("repo", ["edit", "cd {worktree} && make test && ls {repo}"], 0),
        ("repo", ["edit", "cd {worktree} && cd {repo} && make test"], BLOCKED),
        ("repo", ["edit", "cd {worktree} && PATH={repo}/.venv/bin:$PATH make test"], 0),
        ("repo", ["edit", "cd {worktree} && make test; cd {repo} && make test"], BLOCKED),
        ("repo", ["edit", "N=1; cd $(git rev-parse --show-toplevel) && make test"], BLOCKED),
        ("repo", ["cd {worktree} && sed -i s/hi/bye/ app.py"], BLOCKED),
        ("worktree", ["cd ~/unclear && sed -i s/hi/bye/ app.py"], BLOCKED),
        ("repo", ["cd ~/unclear && sed -i s/hi/bye/ app.py", "ls {worktree}"], BLOCKED),
        ("repo", ["sed -i s/hi/bye/ app.py", "ls {worktree}"], BLOCKED),
        ("repo", ["sed -i s/hi/bye/ app.py"], 0),
    ],
)
def test_a_worktree_this_session_edited_needs_checks_run_in_it(tmp_path, repo, worktree, folder, calls, expected):
    """From the main folder, an edit in a worktree the session names is blocked, unless checks ran there."""
    places = {"repo": repo, "worktree": worktree}
    calls = [worktree / "app.py" if call == "edit" else call.format(**places) for call in calls]
    result = run_hook(tmp_path, repo, transcript=write_transcript(tmp_path, *calls, cwd=places[folder]))
    assert result.returncode == expected, f"{calls} in {folder} should exit {expected}:\n{result.stderr}"
    assert expected == 0 or f"{worktree}\n" in result.stderr, "the reason should name the worktree"


def test_each_unchecked_worktree_is_named_per_change(tmp_path, repo, worktree):
    """One message names every unchecked worktree, and a further change names only the worktree it's in."""
    (repo / "app.py").write_text("print('changed')\n")
    transcript = write_transcript(tmp_path, repo / "app.py", worktree / "app.py")
    result = run_hook(tmp_path, repo, transcript=transcript)
    assert f"{repo}\n" in result.stderr and f"{worktree}\n" in result.stderr, f"both need checks:\n{result.stderr}"
    assert stop_until_allowed(tmp_path, repo, transcript)[-1].returncode == 0, "it should give way in the end"
    (repo / "app.py").write_text("print('changed again')\n")
    result = run_hook(tmp_path, repo, transcript=transcript)
    assert f"{repo}\n" in result.stderr and str(worktree) not in result.stderr, "only the main folder changed"


def test_a_claude_md_naming_no_check_command_sends_claude_back_only_once(tmp_path, repo):
    """With no command to look for, no run could satisfy the hook, so one reminder is enough."""
    (repo / "CLAUDE.md").write_text("Done means `pytest` passes.\n")
    (repo / "app.py").write_text("print('changed')\n")
    codes = [result.returncode for result in stop_until_allowed(tmp_path, repo)]
    assert codes == [BLOCKED, 0], f"Claude should be sent back once, not {len(codes) - 1} times"


@pytest.mark.parametrize("where", ["clean_repo", "not_a_repo"])
def test_a_stop_with_nothing_changed_is_allowed(tmp_path, repo, where):
    """A clean repo, or a folder outside git, exits 0 and prints nothing."""
    cwd = repo if where == "clean_repo" else tmp_path
    result = run_hook(tmp_path, cwd)
    assert result.returncode == 0 and result.stderr == "", f"nothing changed, so the stop should pass:\n{result.stderr}"


@pytest.mark.parametrize("payload", ["", "not json", json.dumps({"hook_event_name": "Stop"})])
def test_input_with_no_session_is_allowed(payload):
    """Empty input, input that isn't JSON, or input with no session or folder exits 0."""
    result = subprocess.run(["bash", str(HOOK)], input=payload, capture_output=True, text=True, check=False, timeout=10)
    assert result.returncode == 0, f"malformed input should be allowed:\n{result.stderr}"
