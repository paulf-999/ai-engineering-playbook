# 🧪 Test Stage

**Purpose:** rules Claude follows, and engineers can consult, to check Claude's work before a person sees it, [prove a bug is fixed](#-bug-fixes), [protect tests](#-protecting-the-checks) and run [evals](#-evals).

For test design, see the [testing rules](../testing.md).

## 🪜 Steps

1. Find the repo's one-command checks, such as `make test`, that exit non-zero on failure, and propose one if a check needs several commands.
2. Set a measurable target before starting, such as "all tests in `test_status.py` pass" or "the endpoint returns 200 with the new field".
3. Make the change, run the check, and fix the code until it passes.
4. When reporting the task done, paste the output, not a claim that it passed.

## ⏱️ Keeping Checks Quick

These keep slow checks from delaying the user or tying up their machine:

- 🎯 **Affected Evals Only:** run the [evals](#-evals) (tasks that test Claude) a change affects, by name where the runner allows it. Do a full run only when the user asks or a shared part changes, such as the runner.
- 🎲 **Flaky Tests:** save a failing run's full output, rerun that test alone, and never repeat the whole suite to chase it.
- 🖥️ **Busy Machine:** before a long run, check whether other sessions are running tests or evals, and if so tell the user and offer to wait.
  - **Example Check:** `pgrep -f '/[p]ytest( |$)|^claude -p'` lists the process ID of each `pytest` or `claude -p` run it spots.
- ⏳ **Long Runs:** before a check likely to take over 2 minutes, say roughly how long and why it's needed.

## 🐞 Bug Fixes

Open a bug-fix plan with a failing test, then the fix:

1. Reproduce the bug as a test.
2. Run it, and confirm it fails for the expected reason.
3. Commit the failing test on its own, where the repo's hooks and [`git.md`](../git.md) allow it, or otherwise paste its failing output before the fix.
4. Fix the code without changing that test.
5. Run the test, then the whole suite, and paste both outputs.

## 🔒 Protecting the Checks

Claude can't weaken a test during a fix:

- 🚫 **No Shortcuts:** never edit, skip, delete or loosen a test to make a fix pass.
- 🤔 **Wrong Test:** if the test itself looks wrong, stop and ask.
- 🛡️ **If It Must Always Hold:** a hook can block test edits during a fix, or review can reject a fix that changes an existing test.

## 📸 Screenshot Loop

For UI work, where a browser or screenshot tool is available:

1. Implement the change, and take a screenshot.
2. Compare it with the agreed mock-up, and list the differences.
3. Adjust and repeat; two or three rounds is normal.

## 🧑‍⚖️ Fresh Verifier

- 👁️ **Final Check:** for risky work, ask a fresh-context subagent to run the change, so the author's assumptions don't colour the verdict.
- 📋 **Report Only:** have it exercise the change and its nearest neighbours, then list what differs from the plan, without fixing anything.
- 🔁 **Not a Substitute:** it follows the checks above, which run throughout the task.

## 🧮 Evals

An eval is a real task with checks that define an acceptable result.

- 📚 **Suite:** collect 20 to 50 recent tasks, and replace cases that no longer tell good from bad.
- ⏰ **When:** rerun the affected ones when `CLAUDE.md`, skills, hooks or the model change, or on a set cadence.
- 🚨 **Incidents:** add one for each production incident, written by the team that owned it.
- 🏢 **If CI Can Run Claude:** run the suite there and review any change that lowers the pass rate before merge.

## ⚖️ Governance

- 🗃️ **Evidence:** test output, build logs and screenshots come from the tools, in the session and the PR.
- ✍️ **Approval:** the code owner reviews intent and risk, and the Claude config's owning team approves changes gated by evals.

## 📏 Measures

- ⏱️ **Early Signs:** first-pass CI success, eval pass rate, and time for an incident to become an eval.
- 📉 **Later Results:** review time, change failure rate, and regressions caught in CI against those found in production.

## 📞 Called By

This rule is invoked by [`rules/on_demand/01_standards/ai_sdlc_stages.md`](../ai_sdlc_stages.md), before planning or making a bug fix, or when setting up checks or evals.
