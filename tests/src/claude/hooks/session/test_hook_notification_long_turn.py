"""Tests for the long turn hook, which opens one pop-up window when a Claude turn passes the time limit."""

import json
import os
import shutil
import subprocess

import pytest
from _paths import REPO_ROOT

HOOK = REPO_ROOT / "src" / "claude" / "hooks" / "session" / "hook_notification_long_turn.sh"
TOOLS = ("bash", "basename", "cat", "jq", "mkdir", "rm", "tr")
# stands in for sleep, so a test decides when 10 minutes have passed, and gives up in case a failed test never says so
FAKE_SLEEP = """#!/bin/bash
[[ "$1" == 600 ]] || exit 1
for _ in {1..300}; do [[ -e "$TMPDIR/time_is_up" ]] && exit 0; REAL_SLEEP 0.05; done
exit 1
"""
FAKE_NOTIFIER = """#!/bin/bash
echo "$* ${LONG_TURN_MESSAGE:-}" >> "$TMPDIR/alerts"
"""


@pytest.fixture(scope="module")
def commands(request, tmp_path_factory):
    """Return a folder with only the hook's tools, a fake sleep and the notifier a test asks for."""
    # shared by the module's tests, since macOS takes 0.4 seconds to check each new script the first time it runs
    folder = tmp_path_factory.mktemp("commands")
    for tool in TOOLS:
        (folder / tool).symlink_to(shutil.which(tool))
    for name, script in {"sleep": FAKE_SLEEP, request.param: FAKE_NOTIFIER}.items():
        (folder / name).write_text(script.replace("REAL_SLEEP", shutil.which("sleep")))
        (folder / name).chmod(0o755)
    return folder


@pytest.mark.parametrize(
    ("commands", "events", "expected"),
    [
        ("osascript", ["UserPromptSubmit"], 1),
        ("osascript", ["UserPromptSubmit", "UserPromptSubmit"], 1),
        ("osascript", ["UserPromptSubmit", "Stop"], 0),
        ("osascript", ["UserPromptSubmit", "StopFailure"], 0),
        ("osascript", ["UserPromptSubmit", "Interrupt"], 0),
        ("osascript", ["UserPromptSubmit", "SessionEnd"], 0),
        ("osascript", ["UserPromptSubmit", "PermissionRequest"], 0),
        ("osascript", ["UserPromptSubmit", "PermissionRequest", "PostToolUse"], 1),
        # WSL's notifier is only another way to show the same alert, so one case is enough
        ("powershell.exe", ["UserPromptSubmit"], 1),
    ],
    indirect=["commands"],
)
def test_only_a_turn_still_running_at_the_limit_alerts_and_only_once(commands, tmp_path, events, expected):
    """A running turn alerts once, naming the project, but not one that ended, or is waiting for you to answer."""
    env = {"PATH": str(commands), "TMPDIR": str(tmp_path), "CLAUDE_PROJECT_DIR": "/code/my $(project)"}
    # each timer holds the pipe's write end open until it finishes, so reading to the end waits for them all
    timers, held_by_timers = os.pipe()
    for event in events:
        payload = json.dumps({"hook_event_name": event, "session_id": "s1"})
        options = {"env": env, "pass_fds": [held_by_timers], "capture_output": True, "text": True, "timeout": 10}
        result = subprocess.run(["bash", str(HOOK)], input=payload, check=False, **options)
        assert (result.returncode, result.stdout, result.stderr) == (0, "", ""), f"{event}: {result}"
    (tmp_path / "time_is_up").touch()
    os.close(held_by_timers)
    os.read(timers, 1)
    os.close(timers)
    alerts = (tmp_path / "alerts").read_text() if (tmp_path / "alerts").exists() else ""
    assert alerts.count("still working in my $(project).") == expected


@pytest.mark.parametrize("payload", ["", "not json", json.dumps({"hook_event_name": "UserPromptSubmit"})])
def test_input_with_no_event_or_session_is_ignored(payload):
    """Empty input, input that isn't JSON, or input with no session id exits 0."""
    result = subprocess.run(["bash", str(HOOK)], input=payload, capture_output=True, text=True, check=False, timeout=10)
    assert result.returncode == 0, result.stderr
