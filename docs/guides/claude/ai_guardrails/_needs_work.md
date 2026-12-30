# 🔧 Guardrails That Need Work

**Purpose:** which guardrails were rated as too weak or needing a change, and what was decided about each. It's part of [AI Guardrails](../ai_guardrails.md).

Of the 5 rated this way, 1 has a change still open, and the maintainer has accepted the other 4 as they are:

- 🔧 **Still Open:** the done checks hook, which stops Claude finishing before the repo's checks have run.
- 🤝 **Accepted Rules and Hooks:** the deny rules, plan review hook and behaviour rule.
- 🤝 **Accepted Skill Limit:** Confluence and Jira approval.

## ⚖️ How They Were Rated

These are the scorers' verdicts, which the maintainer's decisions don't change. Of the 22 guardrails, rated between 2026-12-23 and 2026-12-30, 17 are worth keeping and 5 need work:

- 🔧 **Revise:** 2 are worth having, but need to change how they work: the plan review hook and done checks hook.
- 📉 **Not Doing Enough:** 3 are too weak to prevent their problem: the deny rules, behaviour rule, and Confluence and Jira approval.

## 🛠️ Still Open

Only the done checks hook has a change left to decide. In both tables, each number is the guardrail's row in the [full ratings](_all_guardrails.md), and "–" marks a check that isn't rated.

| # | Guardrail | Why | Suggested change |
|---|---|---|---|
| 4 | ✅ Done checks hook | A failure hidden by a later command, such as `make test; git status`, counts as a pass | On 2027-01-12, two weeks after `make install` added the advice to join checks with `&&`, recount how often Claude hides a result this way, then decide whether to reject it |

## 🤝 Kept by Choice

The maintainer decided on 2026-12-29 or 30 to leave these as they are, so don't suggest the change again without new evidence. The table covers the 4 accepted guardrails, a second change to the done checks hook, and changes to 3 unrated checks:

| # | Guardrail | Change turned down | Reason |
|---|---|---|---|
| 1 | 🔑 Deny rules | Turn on Claude Code's sandbox, so scripts can't read `.env` | Not for now, since it can break `gh` and git over SSH on macOS |
| 3 | 🔍 Plan review hook | Check the decisions Claude lists as agreed against your actual answers | You see that list before approving a plan. In a check of 30 recent plans, a Claude reader found 3 of 118 listed decisions unsupported, all minor |
| 4 | ✅ Done checks hook | Count edits by subagents (helper Claudes) | Subagents used edit tools on this repo in only 2 of 476 past sessions, and the hook would have missed files in 1. Their shell edits weren't counted |
| 8 | 🚦 Behaviour rule | Ask before any tool that sends or publishes | The extra prompts would be disruptive |
| 8 | 🚦 Behaviour rule | Block the 5th file edited with no go-ahead | It would have blocked none of the 39 past sessions that edited that many repo files with Claude's edit tools |
| 20 | 📬 Confluence and Jira approval | Ask before the tools that create pages and tickets | The extra prompts would be disruptive |
| – | 🏷️ Commit message | Restore the PR title check | It was removed in [#604](https://github.com/paulf-999/ai-engineering-playbook/pull/604) on 2026-11-27 as too obtrusive, and all 180 commits on `main` from then to [#794](https://github.com/paulf-999/ai-engineering-playbook/pull/794) still fit the format |
| – | 🎈 Over-engineering | Cover new files too | It's a prompt for reviewers, and the [200-line PR limit](../../../../src/sh/git/git_validate_num_line_changes.sh) already counts new files |
| – | 👤 Code owners | Remove the file until there's a second maintainer | The repo is meant for use at work too, so the file is now [protected](../../../../maintenance/protected_files.md) |
