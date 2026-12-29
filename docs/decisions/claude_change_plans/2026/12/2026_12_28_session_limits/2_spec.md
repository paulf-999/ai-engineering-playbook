# Spec: Limit Test Load and Warn about Long Claude Turns

**Saved:** 2026-12-28 20:28 UTC\
**Approved By:** maintainer\
**Edits after Plan:** 1

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - Add `--maxprocesses=4` beside `-n auto`, so machines with fewer cores still use fewer workers.
  - Add one hook script that starts a 10-minute timer per turn and cancels it when the turn ends.
  - Cancel the timer while a question or plan awaits you, and restart it from zero once you answer.
  - Name the project folder in the pop-up, so you can tell which session it is.
  - Open a window through `osascript` on macOS and `powershell.exe` on WSL, and do nothing elsewhere.
  - Keep it open until you click OK, as macOS can hide a notification.
- **Files Changed:**
  - [`pyproject.toml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/pyproject.toml): the worker cap.
  - [`src/claude/hooks/session/hook_notification_long_turn.sh`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/hooks/session/hook_notification_long_turn.sh): the new hook.
  - [`src/sh/claude_install_config/settings.json.j2`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/sh/claude_install_config/settings.json.j2): registers it on turn start and end.
  - [`ai_guardrails.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/ai_guardrails.md), [`getting_started.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/getting_started.md), [`claude_install_config.sh`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/sh/claude_install_config.sh): mention the new hook.
  - `README.md` in [`src/claude/hooks/`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/hooks/README.md) and [`tests/src/claude/`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/claude/README.md): one row each.
  - [`test_hook_notification_long_turn.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/claude/hooks/session/test_hook_notification_long_turn.py) (new), `test_claude_{render_settings,install_config}.py`.
- **Why:** the cap is config only, but Claude Code has no turn timer, so that needs a script.
- **Out of Scope:**
  - Stopping a long turn: the pop-up only warns.
  - A CPU or memory warning: revisit if the machine still slows down after the cap.
  - Test runs in other repos, which keep their own settings.
  - Timing work Claude does after the done checks hook sends it back.
  - Timing Claude after you reject a plan with feedback, until you next answer or send a message.
  - Pausing for permission prompts, so a forgotten one also triggers the pop-up.
