# 🔧 Guardrails That Need Work

**Purpose:** which guardrails are too weak or need changing, and a suggested fix for each. It's part of [AI Guardrails](../ai_guardrails.md).

Of the 42 guardrails rated on 2026-12-23, 26 are worth keeping, 1 stays only because it's [protected](../../../../maintenance/protected_files.md), and 15 need work:

- 🔧 **Revise:** 9 need to change how they work.
- 📉 **Not Doing Enough:** 5 are too weak for the problem they target.
- ❌ **Not Justified:** 1 isn't worth having.

## 🛠️ Suggested Changes

The guardrails with a verdict other than Keep, ordered by how much the repo needs each one (its MoSCoW rating, explained in the [key](_all_guardrails.md#-key)). Each change is a suggestion, not a decision, and each number is the guardrail's row in the [full ratings](_all_guardrails.md).

| # | Guardrail | Why | Suggested change |
|---|---|---|---|
| 1 | 🔑 Deny rules | Scripts can still read `.env`, and some spellings of `rm -rf` still run | Turn on Claude Code's sandbox, and deny key and credential files too |
| 8 | 🚦 Behaviour rule | Nothing stops a message being sent without approval | Make Claude Code ask before any tool that sends or publishes |
| 16 | 🔒 Review secret check | It runs only if Claude remembers it | Check and post in one script, so posting can't skip the check |
| 20 | 🌙 Nightly kaizen limits | `--allowedTools` approves tools but doesn't remove the others | Restrict the run with `--tools` as well |
| 11 | 🔁 Loop and turn limits | Rarely read, and nothing enforces a cap | Test that scripted `claude -p` runs set a turn or time limit |
| 3 | 🔍 Plan review hook | Only 10 of 200 reviews passed its 10 out of 10 bar | Block only below 8, or on an undisclosed decision |
| 7 | 🧱 Code security rule | It's only advice, and Ruff's security checks are off | Turn on Ruff's `S` rules |
| 10 | 🌿 Git rule | Read in under half of the sessions that ran git | Move its key lines to an always-on rule, or load it by hook |
| 4 | ✅ Done checks hook | It misses committed work, new files and failed checks | Compare with the session's starting commit, and check results |
| 18 | 📬 Confluence and Jira approval | Creating a page or ticket outside the skills skips approval | Make Claude Code ask before the Confluence and Jira create tools |
| 19 | 🙈 Prompt log masking | It misses Google and Stripe keys, and quoted JSON secrets | Reuse the review secret check's patterns |
| 36 | 🎈 Over-engineering | It asks for a reason in the PR but never reads one | Pass a PR that gives a reason |
| 26 | 🏷️ Commit message | CI doesn't recheck messages, so `--no-verify` skips it | Decide whether to restore the PR title check removed in [#604](https://github.com/paulf-999/ai-engineering-playbook/pull/604) |
| 25 | 🌱 Branch name | Its header and the git rule mention `release` branches, which it rejects | Make all three agree |
| 41 | 👤 Code owners | The repo has one owner, and their review isn't required | Drop it until there's a second maintainer |
