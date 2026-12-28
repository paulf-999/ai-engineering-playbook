"""Tests for the long turn hook, which opens one pop-up window when a Claude turn passes the time limit."""

import json
import os
import shutil
import subprocess
import time

import pytest
from _paths import REPO_ROOT

HOOK = REPO_ROOT / "src" / "claude" / "hooks" / "session" / "hook_notification_long_turn.sh"
LIMIT = 2
ALERT = "still working in my $(project)."
TOOLS = ("bash", "basename", "cat", "jq", "mkdir", "rm", "sleep", "tr")


@pytest.fixture(params=["osascript", "powershell.exe"])
def machine(request, tmp_path):
    """Return a folder whose bin/ has only the hook's tools and one fake notifier, as on macOS or WSL."""
    (tmp_path / "bin").mkdir()
    for tool in TOOLS:
        (tmp_path / "bin" / tool).symlink_to(shutil.which(tool))
    notifier = tmp_path / "bin" / request.param
    notifier.write_text(f'#!/bin/bash\necho "$* ${{LONG_TURN_MESSAGE:-}}" | tr "\\n" " " >> "{tmp_path}/alerts"\n')
    notifier.chmod(0o755)
    return tmp_path


def send(machine, *events):
    """Run the hook for each event in turn, checking it exits 0, prints nothing and doesn't wait for its timer."""
    env = {"PATH": str(machine / "bin"), "TMPDIR": str(machine), "CLAUDE_PROJECT_DIR": "/code/my $(project)"}
    env = {**env, "CLAUDE_LONG_TURN_SECONDS": str(LIMIT), "HOME": os.environ["HOME"]}
    for event in events:
        payload = json.dumps({"hook_event_name": event, "session_id": "s1"})
        result = subprocess.run(
            ["bash", str(HOOK)], input=payload, env=env, capture_output=True, text=True, check=False, timeout=10
        )
        assert (result.returncode, result.stdout, result.stderr) == (0, "", ""), f"{event}: {result}"


def alerts(machine, expected):
    """Wait past the limit, and longer on a busy machine if an alert is due, then count those naming the project."""
    log = machine / "alerts"
    log.touch()
    time.sleep(LIMIT + 1)
    deadline = time.monotonic() + 15
    while log.read_text().count(ALERT) < expected and time.monotonic() < deadline:
        time.sleep(0.1)
    return log.read_text().count(ALERT)


def test_a_long_turn_alerts_once(machine):
    """A turn past the limit alerts once, naming the project, even if a second message restarted its timer."""
    send(machine, "UserPromptSubmit", "UserPromptSubmit")
    assert alerts(machine, expected=1) == 1


@pytest.mark.parametrize("end", ["Stop", "StopFailure", "Interrupt", "SessionEnd"])
def test_a_turn_that_ends_in_time_never_alerts(machine, end):
    """However the turn ends, its timer is cancelled."""
    send(machine, "UserPromptSubmit", end)
    assert alerts(machine, expected=0) == 0


def test_a_waiting_prompt_pauses_the_timer_until_its_answered(machine):
    """A question or plan prompt cancels the timer, and your answer starts it again from zero."""
    send(machine, "UserPromptSubmit", "PermissionRequest")
    assert alerts(machine, expected=0) == 0, "time spent waiting for you shouldn't count"
    send(machine, "PostToolUse")
    assert alerts(machine, expected=1) == 1, "the timer should start again once you answer"


@pytest.mark.parametrize("payload", ["", "not json", json.dumps({"hook_event_name": "UserPromptSubmit"})])
def test_input_with_no_event_or_session_is_ignored(payload):
    """Empty input, input that isn't JSON, or input with no session id exits 0."""
    result = subprocess.run(["bash", str(HOOK)], input=payload, capture_output=True, text=True, check=False, timeout=10)
    assert result.returncode == 0, result.stderr
