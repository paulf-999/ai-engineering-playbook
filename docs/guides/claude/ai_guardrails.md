# 🛡️ AI Guardrails

**Purpose:** every guardrail in this repo that limits what an AI does, how well each one works, and which need changing.

A guardrail is a check, setting or rule that stops or discourages an unwanted action. Each row links its source, which holds the detail. This page sits in `docs/`, so it's never installed, and a test fails when a hook is missing from it.

## 🔑 Key

| Label | What it means |
|---|---|
| 💪 **Strength** | **Enforced** blocks the action. **Reminder** blocks, then relents. **Reported** flags it without blocking. **Advisory** is an instruction Claude should follow, with nothing to stop it. |
| 🔢 **Score** | How well it prevents its problem, out of 10, judged on its strength, its coverage and the evidence that it fired |
| 🎯 **MoSCoW** | How much the repo needs it: Must, Should, Could or Won't have |
| ⚖️ **Verdict** | **Keep** it, **Revise** it (change how it works), **Not Doing Enough** (too weak for its problem) or **Not Justified** (drop it). **Keep (protected)** replaces Not Justified for a [protected item](../../../maintenance/protected_files.md). |

Evidence covers 618 sessions from 2026-09-21 to 2026-12-23, and CI runs since 2026-11-04 counted once per branch. Session counts are approximate, since some come from building the check itself.

## 💻 While Claude Works

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔑 [Deny rules](../../../src/sh/claude_install_config/settings.json.j2) | Claude reading `.env` files or running `rm -rf` | In tests, blocked `cat .env` and four forms of `rm -rf`, but not a Python script reading `.env` | Enforced | 6 | Must | 📉 Not Doing Enough |
| 2 | 📋 [Plan sections hook](../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Long plans with no Intent or Spec | 49 sessions | Enforced | 7 | Should | ✅ Keep |
| 3 | 🔍 [Plan review hook](../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh) | Unclear plans, or ones hiding a decision | Of 200 reviews: 131 blocked, 58 let through at the cap, 10 passed, 1 failed to run | Reminder | 4 | Should | 🔧 Revise |
| 4 | ✅ [Done checks hook](../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) | Finishing without running the repo's checks | 20 sessions | Reminder | 5 | Should | 🔧 Revise |
| 5 | 🌳 [Worktree edits hook](../../../src/claude/hooks/git/hook_enforcement_worktree_edits.sh) | Two sessions editing the same files | 41 sessions | Reminder | 6 | Should | ✅ Keep |
| 6 | 🔐 [Security rule](../../../src/claude/rules/always_on/01_standards/security.md) | Leaked secrets, injected instructions and `rm -rf` | An A/B eval case covers injected instructions, and row 1 blocks `rm -rf` | Advisory | 5 | Must | ✅ Keep |
| 7 | 🧱 [Code security rule](../../../src/claude/rules/path_scoped/01_standards/code_security.md) | Hard-coded secrets and queries built from input | Loaded in 55 sessions | Advisory | 4 | Should | 📉 Not Doing Enough |
| 8 | 🚦 [Behaviour rule](../../../src/claude/rules/always_on/01_standards/behaviour.md) | Large changes, or messages sent, without your go-ahead | Not tracked | Advisory | 4 | Must | 📉 Not Doing Enough |
| 9 | 🔄 [SDLC workflow rule](../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | Building before you approve the plan | An A/B eval case covers swapped approaches | Advisory | 6 | Must | ✅ Keep |
| 10 | 🌿 [Git rule](../../../src/claude/rules/on_demand/01_standards/git.md) | Stacked PRs, mixed-up changes and lost branches | Read in 144 sessions, while 334 ran git | Advisory | 4 | Should | 🔧 Revise |
| 11 | 🔁 [Loop](../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turn](../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) limits | Unattended runs that loop or overspend | Loop rule read in 17 sessions, turn rule in 7 | Advisory | 3 | Should | 📉 Not Doing Enough |
| 12 | 🗝️ [Permission rule](../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | Permissions wider than a task needs | Read in 13 sessions | Advisory | 4 | Could | ✅ Keep |

The [long turn hook](../../../src/claude/hooks/session/hook_notification_long_turn.sh) isn't rated, since its pop-up only tells you that a turn is running long and limits nothing.

## 🧰 Skills and Agents

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 13 | 👓 [Read-only code reviewer](../../../src/claude/agents/core/code-reviewer/AGENT.md) | A reviewer editing the code it judges | Its tool list has no edit or shell tool | Enforced | 9 | Should | ✅ Keep |
| 14 | ✍️ [Technical writer with no shell](../../../src/claude/agents/core/technical-writer/AGENT.md) | A drafting agent publishing its own text | Its tool list has no shell tool | Enforced | 8 | Could | ✅ Keep |
| 15 | 🔀 [Create-PR limits](../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) | Commits to `main`, force-pushes and staged secret files | Not tracked | Advisory | 5 | Should | ✅ Keep |
| 16 | 🔒 [Review secret check](../../../src/claude/skills/_git_skills/git-review-pr/references/_implementation.md#-secret-check) | Posting a secret in a PR comment | Not tracked | Advisory | 5 | Must | 🔧 Revise |
| 17 | 🙋 [Review approval](../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) | Posting unseen reviews, or obeying text in a PR | Not tracked | Advisory | 6 | Must | ✅ Keep |
| 18 | 📬 [Confluence](../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [Jira](../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) approval | Pages or tickets created before you see them | Not tracked | Advisory | 5 | Should | 📉 Not Doing Enough |
| 19 | 🙈 [Prompt log masking](../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) | Secrets written to a prompt report | Not tracked, though tests cover it | Enforced | 6 | Should | 🔧 Revise |
| 20 | 🌙 [Nightly kaizen limits](../../../src/sh/claude_run_kaizen_nightly.sh) | An unattended run editing other files, leaking a secret or merging | Not tracked | Enforced | 7 | Must | 🔧 Revise |

## 🔀 Before Merge

Pre-commit hooks run on each commit, though `--no-verify` skips them. CI is the set of checks GitHub runs on each PR, and only rows 21 to 23, 32, 33 and 35 can block a merge or push there.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 21 | 🏰 `protect_main` ruleset: PRs only | Direct pushes, force-pushes and deletion of `main`, with no bypass | Not tracked | Enforced | 9 | Must | ✅ Keep |
| 22 | 🚧 `protect_main` ruleset: required checks | Merging while the tests, lint or PR file limit fail | Not tracked | Enforced | 9 | Must | ✅ Keep |
| 23 | 🕵️ GitHub push protection | Pushing a known type of secret | Not tracked | Enforced | 8 | Must | ✅ Keep |
| 24 | 🏠 [No commits to `main`](../../../.pre-commit-config.yaml) | Local commits on `main` | 26 sessions | Enforced | 7 | Could | ✅ Keep |
| 25 | 🌱 [Branch name](../../../src/sh/git/git_validate_branch_name.sh) | Branches that break the naming rules | 47 sessions | Enforced | 7 | Could | 🔧 Revise |
| 26 | 🏷️ [Commit message](../../../.pre-commit-config.yaml) | Messages that aren't Conventional Commits | 7 sessions | Enforced | 5 | Could | 🔧 Revise |
| 27 | 🔏 [Private key check](../../../.pre-commit-config.yaml) | Committing a private key | Never | Enforced | 7 | Should | ✅ Keep |
| 28 | 💰 [Always-on budget](../../../src/sh/claude_validate_always_on_budget.sh) | Too much text loading into every session | 24 sessions | Enforced | 8 | Should | ✅ Keep |
| 29 | 💸 [Context-cost report](../../../src/sh/claude_report_context_cost.sh) | A stale token report | Rewrites and stages the report itself | Reported | 4 | Won't | 🔒 Keep (protected) |
| 30 | 🧹 [Linters](../../../.pre-commit-config.yaml) for Python, shell, YAML, Makefile and markdown | Badly formatted or risky code | 97 sessions | Enforced | 7 | Should | ✅ Keep |
| 31 | 🗑️ [Housekeeping hooks](../../../.pre-commit-config.yaml), such as large files and whitespace | Clutter and merge markers in commits | Not tracked | Enforced | 6 | Could | ✅ Keep |
| 32 | 🧪 [Tests job](../../../.github/workflows/ci.yml), including [rule size](../../../tests/src/claude/test_rules_structure.py) | Broken scripts and hooks, and rules over 110 lines | Failed on 1 branch | Enforced | 8 | Must | ✅ Keep |
| 33 | 📦 [PR file limit](../../../src/sh/git/git_validate_num_file_changes.sh) | PRs of over 20 files | Failed on 6 branches | Enforced | 7 | Should | ✅ Keep |
| 34 | 📏 [PR line limit](../../../src/sh/git/git_validate_num_line_changes.sh) | PRs of over 200 lines | Failed on 1 branch | Reported | 5 | Could | ✅ Keep |
| 35 | 🧼 [Lint job](../../../.github/workflows/ci.yml) | Commits that skipped the pre-commit hooks | Failed on 9 branches | Enforced | 8 | Must | ✅ Keep |
| 36 | 🎈 [Over-engineering](../../../src/sh/git/git_validate_pr_growth.sh) | Rewrites that add over twice the lines they remove | Failed on 2 branches | Reported | 4 | Could | 🔧 Revise |
| 37 | 🚶 [Open PRs](../../../src/sh/git/git_validate_open_prs.sh) | An author opening PRs faster than they're reviewed | Failed on 5 branches | Reported | 5 | Could | ✅ Keep |
| 38 | 🔖 [Skill versions](../../../src/sh/git/git_validate_skill_versions.sh) | Skill changes with no version bump | Failed on 4 branches | Reported | 6 | Could | ✅ Keep |
| 39 | 🚥 [Risk level](../../../src/sh/git/git_validate_risk_level.sh) | PRs that state no risk level | Failed on 3 branches | Reported | 5 | Could | ✅ Keep |
| 40 | 🩺 [pip-audit](../../../.github/workflows/pip_audit.yml), weekly | Known vulnerabilities in dependencies | Never | Reported | 6 | Should | ✅ Keep |
| 41 | 👤 [Code owners](../../../.github/CODEOWNERS) | High-risk changes going unnoticed | Not tracked | Reported | 2 | Won't | ❌ Not Justified |
| 42 | 🤖 [AI PR standards](../../../.github/ai_pr_standards.md) and review status | Unneeded AI additions and unreviewed findings | Not tracked | Reported | 3 | Could | ✅ Keep |

## 🔧 Needs Work

The guardrails with a verdict other than Keep, with the ones the repo needs most first. Each change is a suggestion, not a decision.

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

## 🕳️ Known Gaps

What no guardrail here stops, each confirmed in the settings or by a test:

- 🐍 **Scripts Reading `.env`:** a Python script or `source .env` still reads the file, although `cat .env` is blocked.
- 🚦 **Most CI Checks Don't Block:** `protect_main` requires only the tests, lint and the PR file limit, so a PR can merge while others fail.
- 🙋 **No Human Approval:** `protect_main` requires no approving review, so a PR can merge without a person reading it.
- 📨 **Sending and Deleting:** approval before sending rests on instructions, and the deny rules miss some spellings of `rm -rf`, such as `rm -Rf` and `rm -rfv`.
- 🔎 **Secrets of an Unknown Shape:** before a commit, only private keys are detected by content, and push protection catches only known types.

## 🧪 How These Were Scored

- 🤖 **Scorers:** three Claude Sonnet readers, not people, rated every row on 2026-12-23, each in its own copy of `main` at `3a5a251` plus this page's tables.
- 🙈 **Cold:** they had no session context, and their copies left out the earlier verdicts and the protected files list.
- 🧮 **Median:** each rating is the middle of the three, with MoSCoW and verdicts ordered from best to worst as the key lists them.
- 🔁 **Second Run:** the first run was discarded, because some of the evidence it was given was out of date.
- 🔄 **Re-Rated Rows:** three new cold Sonnet readers re-rated rows 1, 6, 22 and 35 the same day, on `58a1e06` plus the `rm -rf` rules and required lint check. An earlier run was discarded, because its readers could see the old ratings.
