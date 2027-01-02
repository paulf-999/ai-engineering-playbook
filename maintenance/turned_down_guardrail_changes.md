# 🤝 Turned-Down Guardrail Changes

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** changes to the [AI guardrails](../docs/guides/claude/ai_guardrails.md), and the reviews around them, that the maintainer turned down between 2026-11-18 and 2027-01-02, so nobody suggests them again without new evidence.

| Guardrail | Change turned down | Reason |
|---|---|---|
| ⛔ Block risky deletes and password reads | Turn on Claude Code's sandbox, so scripts can't read `.env` | Not for now, since it can break `gh` and git over SSH on macOS |
| ⛔ Block risky deletes and password reads | Add more deny rules, which block commands by their text | They can't see inside a script, so four rounds of them, up to [#788](https://github.com/paulf-999/ai-engineering-playbook/pull/788), didn't raise the guardrail's 6/10 rating |
| ✅ Remind Claude to run the tests before it finishes | Count edits by subagents (helper Claudes) | Subagents used edit tools on this repo in only 2 of 476 past sessions, and the hook would have missed files in 1. Their shell edits weren't counted |
| ✅ Remind Claude to run the tests before it finishes | Catch its [extra reminders and rare misses](../src/claude/hooks/README.md#-done-checks) | Most would bring back the parsing of shell commands that [#960](https://github.com/paulf-999/ai-engineering-playbook/pull/960) removed to make the hook simpler |
| 🚦 Make Claude ask before big changes | Ask before any tool that sends or publishes | The extra prompts would be disruptive |
| 🚦 Make Claude ask before big changes | Block the 5th file edited with no go-ahead | It would have blocked none of the 39 past sessions that edited that many repo files with Claude's edit tools |
| 📬 Approve pages and tickets before they're created | Ask before the tools that create pages and tickets | The extra prompts would be disruptive |
| 🏷️ Commit message | Restore the PR title check | It was removed in [#604](https://github.com/paulf-999/ai-engineering-playbook/pull/604) on 2026-11-27 as too obtrusive, and all 180 commits on `main` from then to [#794](https://github.com/paulf-999/ai-engineering-playbook/pull/794) still fit the format |
| 🎈 Warn when a rewrite makes code much longer | Cover new files too | It's a prompt for reviewers, and the [200-line PR limit](../src/sh/git/git_validate_num_line_changes.sh) already counts new files |
| 👤 Name an owner for each high-risk file | Remove the file until there's a second maintainer | The repo is meant for use at work too, so the file is now [protected](protected_files.md) |
| 📏 PR size | Fail a PR that changes files outside a scope its author declares | Built, then removed in [#616](https://github.com/paulf-999/ai-engineering-playbook/pull/616) as too complex, since it added a step to every PR and only recorded intent |
| 🤖 AI PR standards | Make the review status or open-PR check block a merge | The review status led to fixes without blocking, and requiring it would have blocked 20 of 65 merged PRs |
| 🧠 [`claude-kaizen`](../src/claude/skills/_claude_skills/claude-kaizen/SKILL.md), which drafts rules from corrections | Remind Claude to run it at the start of a session | Removed in [#688](https://github.com/paulf-999/ai-engineering-playbook/pull/688), since 5 runs proposed 8 rules and none was kept |
| 🏛️ [Governance audit](quality/governance_audit.md) | Bring back the halving test, or retire a part because it went unused | Both were dropped in [#388](https://github.com/paulf-999/ai-engineering-playbook/pull/388), and [unused isn't a reason to cut](protected_files.md) |
