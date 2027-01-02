# 🤝 Turned-Down Guardrail Changes

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** changes to the [AI guardrails](../docs/guides/claude/ai_guardrails.md) that the maintainer turned down between 2026-12-29 and 2027-01-02, so nobody suggests them again without new evidence.

| Guardrail | Change turned down | Reason |
|---|---|---|
| ⛔ Block risky deletes and password reads | Turn on Claude Code's sandbox, so scripts can't read `.env` | Not for now, since it can break `gh` and git over SSH on macOS |
| ✅ Remind Claude to run the tests before it finishes | Count edits by subagents (helper Claudes) | Subagents used edit tools on this repo in only 2 of 476 past sessions, and the hook would have missed files in 1. Their shell edits weren't counted |
| ✅ Remind Claude to run the tests before it finishes | Catch its [extra reminders and rare misses](../src/claude/hooks/README.md#-done-checks) | Most would bring back the parsing of shell commands that [#960](https://github.com/paulf-999/ai-engineering-playbook/pull/960) removed to make the hook simpler |
| 🚦 Make Claude ask before big changes | Ask before any tool that sends or publishes | The extra prompts would be disruptive |
| 🚦 Make Claude ask before big changes | Block the 5th file edited with no go-ahead | It would have blocked none of the 39 past sessions that edited that many repo files with Claude's edit tools |
| 📬 Approve pages and tickets before they're created | Ask before the tools that create pages and tickets | The extra prompts would be disruptive |
| 🏷️ Commit message | Restore the PR title check | It was removed in [#604](https://github.com/paulf-999/ai-engineering-playbook/pull/604) on 2026-11-27 as too obtrusive, and all 180 commits on `main` from then to [#794](https://github.com/paulf-999/ai-engineering-playbook/pull/794) still fit the format |
| 🎈 Warn when a rewrite makes code much longer | Cover new files too | It's a prompt for reviewers, and the [200-line PR limit](../src/sh/git/git_validate_num_line_changes.sh) already counts new files |
| 👤 Name an owner for each high-risk file | Remove the file until there's a second maintainer | The repo is meant for use at work too, so the file is now [protected](protected_files.md) |
