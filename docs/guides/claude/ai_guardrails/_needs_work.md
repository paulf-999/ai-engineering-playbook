# 🔧 Guardrails That Need Work

**Purpose:** which guardrails are too weak or need changing, with a suggested fix or the reason it was turned down. It's part of [AI Guardrails](../ai_guardrails.md).

Of the 44 guardrails, rated on 2026-12-23 or, for 2 added later and 12 re-rated, on 2026-12-29, 34 are worth keeping, 2 stay only because they're [protected](../../../../maintenance/protected_files.md), and 8 need work:

- 🔧 **Revise:** 6 need to change how they work.
- 📉 **Not Doing Enough:** 2 are too weak for the problem they target.

## 🛠️ Suggested Changes

These 3 have a change still open, and the other 5 (rows 3, 8, 18, 26 and 36) are under [Kept by Choice](#-kept-by-choice). They're ordered by how much the repo needs each one (its MoSCoW rating, explained in the [key](_all_guardrails.md#-key)). Each change is a suggestion, not a decision, and each number is the guardrail's row in the [full ratings](_all_guardrails.md).

| # | Guardrail | Why | Suggested change |
|---|---|---|---|
| 1 | 🔑 Deny rules | Some login files, such as the GitHub CLI's, Docker's and Google Cloud's, have no rule. Neither do commands that name another version of `.env`, such as `source .env.local`. Rarer deletes, such as `rm -irf`, aren't blocked outright, though they needed approval in a live test in the default permission mode | Add `Read` rules for those login files |
| 4 | ✅ Done checks hook | Edits by subagents (helper Claudes) are missed, and a failure hidden by a later command, such as `make test; git status`, counts as a pass | On 2027-01-12, two weeks after `make install` added the advice to join checks with `&&`, recount how often Claude hides a result this way, then decide whether to reject it |
| 19 | 🙈 Prompt log masking | It misses secrets in plain prose, values after `:=`, `=>` or names such as `DB_PASS`, `curl -u` passwords, a `pwd=` password starting with `/`, and some key formats, such as Hugging Face's | Add patterns for those separators, names and key formats |

## 🤝 Kept by Choice

The maintainer decided on 2026-12-29 to leave these as they are, so don't suggest the change again without new evidence:

| # | Guardrail | Change turned down | Reason |
|---|---|---|---|
| 1 | 🔑 Deny rules | Turn on Claude Code's sandbox, so scripts can't read `.env` | Not for now, since it can break `gh` and git over SSH on macOS |
| 3 | 🔍 Plan review hook | Check the decisions Claude lists as agreed against your actual answers | You see that list before approving a plan. In a check of 30 recent plans, a Claude reader found 3 of 118 listed decisions unsupported, all minor |
| 8 | 🚦 Behaviour rule | Ask before any tool that sends or publishes | The extra prompts would be disruptive |
| 8 | 🚦 Behaviour rule | Block the 5th file edited with no go-ahead | It would have blocked none of the 39 past sessions that edited that many repo files with Claude's edit tools |
| 18 | 📬 Confluence and Jira approval | Ask before the tools that create pages and tickets | The extra prompts would be disruptive |
| 26 | 🏷️ Commit message | Restore the PR title check | It was removed in [#604](https://github.com/paulf-999/ai-engineering-playbook/pull/604) as too obtrusive |
| 36 | 🎈 Over-engineering | Cover new files too | It's a prompt for reviewers, and the [200-line PR limit](../../../../src/sh/git/git_validate_num_line_changes.sh) already counts new files |
| 41 | 👤 Code owners | Remove the file until there's a second maintainer | The repo is meant for use at work too, so the file is now protected |
