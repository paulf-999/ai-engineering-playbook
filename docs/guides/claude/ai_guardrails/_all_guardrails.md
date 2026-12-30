# 📋 All Guardrails

**Purpose:** where to find each guardrail's rating, what the ratings mean and how they were scored, as the detail behind [AI Guardrails](../ai_guardrails.md).

The ratings are on three pages, by when each guardrail acts:

| Page | What it rates | Guardrails |
|---|---|---|
| 💻 [While Claude Works](_all_guardrails/_while_claude_works.md) | Deny rules, hooks and rules that act during a session | 14 (rows 1 to 14) |
| 🧰 [Skills and Agents](_all_guardrails/_skills_and_agents.md) | Limits built into skills, agents and the nightly run | 8 (rows 15 to 22) |
| 🔀 [Before Merge](_all_guardrails/_before_merge.md) | Commit hooks, CI checks and GitHub settings | 22 (rows 23 to 44) |

Each rating row links its source, which holds the detail. A test fails when a hook is missing from these pages. They sit in `docs/`, so they're never installed with the Claude setup.

## 🔑 Key

| Label | What it means |
|---|---|
| 💪 **Strength** | How firmly it acts: Enforced, Reminder, Reported or Advisory, as the [table below](#-how-firm-they-are) explains |
| 🔢 **Score** | How well it prevents its problem, out of 10, judged on its strength, its coverage and the evidence that it fired |
| 🎯 **MoSCoW** | How much the repo needs it: Must, Should, Could or Won't have |
| ⚖️ **Verdict** | **Keep** it, **Revise** it (change how it works), **Not Doing Enough** (too weak for its problem) or **Not Justified** (drop it). **Keep (protected)** replaces Not Justified for a [protected item](../../../../maintenance/protected_files.md). |

Evidence covers 618 sessions from 2026-09-21 to 2026-12-23, and CI runs since 2026-11-04 counted once per branch. Session counts are approximate, since some come from building the check itself. Rows re-rated on 2026-12-29 also cite later tests and runs. Rows 34, 36 and 39 count CI failures up to 2026-12-29, but weren't re-scored.

## 🚦 How Firm They Are

Every guardrail has one of four strengths:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | A long plan that a second Claude scores too low is sent back up to twice, then shown to you |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines fails a check, but can still merge |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to get your go-ahead before a big change |

## 🧪 How These Were Scored

- 🤖 **Scorers:** three Claude Sonnet readers, not people, rated every row but 13 and 14 on 2026-12-23, each in its own copy of `main` at `3a5a251` plus the three tables.
- 🙈 **Cold:** they had no session context, and their copies left out the earlier verdicts and the protected files list.
- 🧮 **Median:** each rating is the middle of the three, with MoSCoW and verdicts ordered from best to worst as the key lists them.
- 🔁 **Second Run:** the first run was discarded, because some of the evidence it was given was out of date.
- 🔄 **Re-Rated Rows:** three new cold Sonnet readers re-rated rows 1, 6, 24 and 37 the same day, on `58a1e06` plus the `rm -rf` rules and required lint check. An earlier run was discarded, because its readers could see the old ratings.
- 🛠️ **Rows Re-Rated after Changes:** three new cold Sonnet readers re-rated rows 1, 3, 4, 7, 10, 11, 18, 22, 27 and 38 on 2026-12-29, on `28fc6fb` with every old rating removed. Three more re-rated row 21 the same way, once its masking changed, again once it masked connection URL passwords and bearer tokens, again once it masked values after flags and more key formats, and again on 2026-12-30, once it masked `curl` logins, names such as `DB_PASS` and more key formats. Three more re-rated row 3 once writing style stopped blocking a plan, and three re-rated row 4 once it covered shell edits and every named check, again once it stopped counting checks a pipe could hide or a command only mentioned, and again once it covered every worktree. Three re-rated row 1 once it refused commands naming `.env`, and again once it covered more delete spellings and secret files, just before it covered `.env` outside the current folder, again once it covered `~/.ssh`, again once a live test showed it covers `rm -rf` behind `/bin/rm` and `sudo`, again once it covered files such as `.env.local` in any folder, and again on 2026-12-30, once it covered reads of the GitHub CLI, Docker and Google Cloud login files, just before it covered commands naming them, and again once it covered commands that print a login token, and three re-rated row 8 once past sessions were counted. Another three re-rated row 7 once gitleaks scanned every commit in a PR and checked connection URLs, again once the row said only Python queries are checked, and again once PRs were scanned with the settings on `main`.
- 🆕 **Added Rows:** three new cold Sonnet readers rated rows 13 and 14 on 2026-12-29, on `71517c9` plus those rows, with every old rating removed. All three gave the same ratings.
