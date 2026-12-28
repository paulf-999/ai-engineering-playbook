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


class Machine:
    """A Mac or WSL machine, with its commands in one folder and its state in another."""

    def __init__(self, commands, folder):
        """Keep both folders, and open the pipe that shows when every timer has finished."""
        self.commands, self.folder = commands, folder
        # each timer holds the pipe's write end open until it finishes, so reading to the end waits for them all
        self.timers, self.held_by_timers = os.pipe()

    def send(self, *events):
        """Run the hook for each event in turn, checking it exits 0, prints nothing and doesn't wait for its timer."""
        env = {"PATH": str(self.commands), "TMPDIR": str(self.folder), "CLAUDE_PROJECT_DIR": "/code/my $(project)"}
        for event in events:
            payload = json.dumps({"hook_event_name": event, "session_id": "s1"})
            result = subprocess.run(
                ["bash", str(HOOK)],
                input=payload,
                env=env,
                pass_fds=[self.held_by_timers],
                capture_output=True,
                text=True,
                check=False,
                timeout=10,
            )
            assert (result.returncode, result.stdout, result.stderr) == (0, "", ""), f"{event}: {result}"

    def alerts_once_time_is_up(self):
        """Let 10 minutes pass, wait for every timer to finish, then count the alerts that name the project."""
        (self.folder / "time_is_up").touch()
        os.close(self.held_by_timers)
        os.read(self.timers, 1)
        os.close(self.timers)
        self.timers, self.held_by_timers = os.pipe()
        (self.folder / "time_is_up").unlink()
        log = self.folder / "alerts"
        return log.read_text().count("still working in my $(project).") if log.exists() else 0


@pytest.fixture(scope="module", params=["osascript", "powershell.exe"])
def commands(request, tmp_path_factory):
    """Return a folder with only the hook's tools, a fake sleep and macOS's notifier, then the same with WSL's."""
    # shared by the module's tests, since macOS takes 0.4 seconds to check each new script the first time it runs
    folder = tmp_path_factory.mktemp("commands")
    for tool in TOOLS:
        (folder / tool).symlink_to(shutil.which(tool))
    for name, script in {"sleep": FAKE_SLEEP, request.param: FAKE_NOTIFIER}.items():
        (folder / name).write_text(script.replace("REAL_SLEEP", shutil.which("sleep")))
        (folder / name).chmod(0o755)
    return folder


@pytest.fixture
def machine(commands, tmp_path):
    """Return a machine with its own empty state."""
    return Machine(commands, tmp_path)


def test_a_long_turn_alerts_once(machine):
    """A turn past the limit alerts once, naming the project, even if a second message restarted its timer."""
    machine.send("UserPromptSubmit", "UserPromptSubmit")
    assert machine.alerts_once_time_is_up() == 1


@pytest.mark.parametrize("end", ["Stop", "StopFailure", "Interrupt", "SessionEnd"])
def test_a_turn_that_ends_in_time_never_alerts(machine, end):
    """However the turn ends, its timer is cancelled."""
    machine.send("UserPromptSubmit", end)
    assert machine.alerts_once_time_is_up() == 0


def test_a_waiting_prompt_pauses_the_timer_until_its_answered(machine):
    """A question or plan prompt cancels the timer, and your answer starts it again from zero."""
    machine.send("UserPromptSubmit", "PermissionRequest")
    assert machine.alerts_once_time_is_up() == 0, "time spent waiting for you shouldn't count"
    machine.send("PostToolUse")
    assert machine.alerts_once_time_is_up() == 1, "the timer should start again once you answer"


@pytest.mark.parametrize("payload", ["", "not json", json.dumps({"hook_event_name": "UserPromptSubmit"})])
def test_input_with_no_event_or_session_is_ignored(payload):
    """Empty input, input that isn't JSON, or input with no session id exits 0."""
    result = subprocess.run(["bash", str(HOOK)], input=payload, capture_output=True, text=True, check=False, timeout=10)
    assert result.returncode == 0, result.stderr
