# 📋 All Guardrails

**Purpose:** the strength, evidence, score and verdict for each guardrail, as the detail behind [AI Guardrails](../ai_guardrails.md).

Each row links its source, which holds the detail. A test fails when a hook is missing from this page. These pages sit in `docs/`, so they're never installed with the Claude setup.

## 🔑 Key

| Label | What it means |
|---|---|
| 💪 **Strength** | How firmly it acts: Enforced, Reminder, Reported or Advisory, as the [table below](#-how-firm-they-are) explains |
| 🔢 **Score** | How well it prevents its problem, out of 10, judged on its strength, its coverage and the evidence that it fired |
| 🎯 **MoSCoW** | How much the repo needs it: Must, Should, Could or Won't have |
| ⚖️ **Verdict** | **Keep** it, **Revise** it (change how it works), **Not Doing Enough** (too weak for its problem) or **Not Justified** (drop it). **Keep (protected)** replaces Not Justified for a [protected item](../../../../maintenance/protected_files.md). |

Evidence covers 618 sessions from 2026-09-21 to 2026-12-23, and CI runs since 2026-11-04 counted once per branch. Session counts are approximate, since some come from building the check itself. Rows re-rated on 2026-12-29 also cite later tests and runs.

## 🚦 How Firm They Are

Every guardrail has one of four strengths:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | A long plan that a second Claude scores too low is sent back up to twice, then shown to you |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines fails a check, but can still merge |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to get your go-ahead before a big change |

## 💻 While Claude Works

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔑 [Deny rules](../../../../src/sh/claude_install_config/settings.json.j2) | Claude reading `.env`, key or credential files, or running `rm -rf` | In tests, blocked 10 such files and 21 spellings of `rm -rf`, but not a Python script reading `.env` | Enforced | 5 | Must | 📉 Not Doing Enough |
| 2 | 📋 [Plan sections hook](../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Long plans with no Intent or Spec | 49 sessions | Enforced | 7 | Should | ✅ Keep |
| 3 | 🔍 [Plan review hook](../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh) | Unclear plans, or ones hiding a decision | Blocked 131 of 200 reviews at its old bar of 10 out of 10. It now blocks below 8, or below 10 for decisions | Reminder | 5 | Could | 🔧 Revise |
| 4 | ✅ [Done checks hook](../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) | Finishing without running the repo's checks | 20 sessions, before it also covered committed work, new files and failed checks | Reminder | 5 | Should | 🔧 Revise |
| 5 | 🌳 [Worktree edits hook](../../../../src/claude/hooks/git/hook_enforcement_worktree_edits.sh) | Two sessions editing the same files | 41 sessions | Reminder | 6 | Should | ✅ Keep |
| 6 | 🔐 [Security rule](../../../../src/claude/rules/always_on/01_standards/security.md) | Leaked secrets, injected instructions and `rm -rf` | An A/B eval case covers injected instructions, and row 1 blocks `rm -rf` | Advisory | 5 | Must | ✅ Keep |
| 7 | 🧱 [Code security rule](../../../../src/claude/rules/path_scoped/01_standards/code_security.md), [Ruff's security checks](../../../../pyproject.toml) and [gitleaks](../../../../.pre-commit-config.yaml), a secret scanner with [a rule for connection URLs](../../../../.gitleaks.toml) that also [scans each PR](../../../../src/sh/git/git_validate_secret_scan.sh) with the settings on `main` | Common types of hard-coded secret, and Python database queries built from input | Rule loaded in 55 sessions. In tests, Ruff failed a hard-coded password and 4 of 5 unsafe queries. Gitleaks failed an API key in YAML, even once a later commit removed it, a password in a connection URL, and a [demo PR](https://github.com/paulf-999/ai-engineering-playbook/pull/763) that excused its own key | Enforced | 7 | Must | ✅ Keep |
| 8 | 🚦 [Behaviour rule](../../../../src/claude/rules/always_on/01_standards/behaviour.md) | Large changes, or messages sent, without your go-ahead | Not tracked | Advisory | 4 | Must | 📉 Not Doing Enough |
| 9 | 🔄 [SDLC workflow rule](../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | Building before you approve the plan | An A/B eval case covers swapped approaches | Advisory | 6 | Must | ✅ Keep |
| 10 | 🌿 Git rule, [always loaded](../../../../src/claude/rules/always_on/01_standards/behaviour.md) and [on demand](../../../../src/claude/rules/on_demand/01_standards/git.md) | Stacked PRs, mixed-up changes and lost branches | Read in 144 of the 334 sessions that ran git, before four key lines loaded in every session | Advisory | 4 | Should | ✅ Keep |
| 11 | 🔁 [Loop](../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turn](../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) limits, with a [test](../../../../tests/src/test_claude_run_limits.py) | Unattended runs that loop or overspend | Loop rule read in 17 sessions, turn rule in 7. The test fails when a scripted run has no limit | Enforced | 5 | Should | ✅ Keep |
| 12 | 🗝️ [Permission rule](../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | Permissions wider than a task needs | Read in 13 sessions | Advisory | 4 | Could | ✅ Keep |
| 43 | ✂️ [Minimum code instruction](../../../../src/claude/CLAUDE.md) | Code, options and abstractions nobody asked for | Loads in every session, but its effect isn't tracked | Advisory | 4 | Should | ✅ Keep |
| 44 | 🧰 [Proportionality rule](../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) | Heavy fixes for small problems | Read in 4 sessions since 2026-12-03. In tests, Claude avoided a needless script in 20 of 20 runs with it, and 13 of 20 without | Advisory | 5 | Should | ✅ Keep |

The [long turn hook](../../../../src/claude/hooks/session/hook_notification_long_turn.sh) isn't rated, since its pop-up only tells you that a turn is running long and limits nothing.

## 🧰 Skills and Agents

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 13 | 👓 [Read-only code reviewer](../../../../src/claude/agents/core/code-reviewer/AGENT.md) | A reviewer editing the code it judges | Its tool list has no edit or shell tool | Enforced | 9 | Should | ✅ Keep |
| 14 | ✍️ [Technical writer with no shell](../../../../src/claude/agents/core/technical-writer/AGENT.md) | A drafting agent publishing its own text | Its tool list has no shell tool | Enforced | 8 | Could | ✅ Keep |
| 15 | 🔀 [Create-PR limits](../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) | Commits to `main`, force-pushes and staged secret files | Not tracked | Advisory | 5 | Should | ✅ Keep |
| 16 | 🔒 [Review secret check](../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh) | Posting a secret in a PR comment | On 2026-12-29, posted 8 reviews and refused 1, a false alarm over sample text | Enforced | 6 | Should | ✅ Keep |
| 17 | 🙋 [Review approval](../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) | Posting unseen reviews, or obeying text in a PR | Not tracked | Advisory | 6 | Must | ✅ Keep |
| 18 | 📬 [Confluence](../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [Jira](../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) approval | Pages or tickets created before you see them | Not tracked | Advisory | 5 | Should | 📉 Not Doing Enough |
| 19 | 🙈 [Prompt log masking](../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) | Secrets written to a prompt report | Not tracked, though tests cover it | Enforced | 5 | Should | 🔧 Revise |
| 20 | 🌙 [Nightly kaizen limits](../../../../src/sh/claude_run_kaizen_nightly.sh) | An unattended run editing other files, leaking a secret or merging | In live tests, refused edits outside the rules and reads outside its folders | Enforced | 8 | Must | ✅ Keep |

## 🔀 Before Merge

Pre-commit hooks run on each commit, though `--no-verify` skips them. CI is the set of checks GitHub runs on each PR, and only rows 21 to 23, 32, 33 and 35, and row 7's secret scan, can block a merge or push there.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 21 | 🏰 `protect_main` ruleset: PRs only | Direct pushes, force-pushes and deletion of `main`, with no bypass | Not tracked | Enforced | 9 | Must | ✅ Keep |
| 22 | 🚧 `protect_main` ruleset: required checks | Merging while the tests, lint, PR file limit or secret scan fail | Not tracked | Enforced | 9 | Must | ✅ Keep |
| 23 | 🕵️ GitHub push protection | Pushing a known type of secret | Not tracked | Enforced | 8 | Must | ✅ Keep |
| 24 | 🏠 [No commits to `main`](../../../../.pre-commit-config.yaml) | Local commits on `main` | 26 sessions | Enforced | 7 | Could | ✅ Keep |
| 25 | 🌱 [Branch name](../../../../src/sh/git/git_validate_branch_name.sh) | Branches that break the naming rules | 47 sessions | Enforced | 8 | Could | ✅ Keep |
| 26 | 🏷️ [Commit message](../../../../.pre-commit-config.yaml) | Messages that aren't Conventional Commits | 7 sessions | Enforced | 5 | Could | 🔧 Revise |
| 27 | 🔏 [Private key check](../../../../.pre-commit-config.yaml) | Committing a private key | Never | Enforced | 7 | Should | ✅ Keep |
| 28 | 💰 [Always-on budget](../../../../src/sh/claude_validate_always_on_budget.sh) | Too much text loading into every session | 24 sessions | Enforced | 8 | Should | ✅ Keep |
| 29 | 💸 [Context-cost report](../../../../src/sh/claude_report_context_cost.sh) | A stale token report | Rewrites and stages the report itself | Reported | 4 | Won't | 🔒 Keep (protected) |
| 30 | 🧹 [Linters](../../../../.pre-commit-config.yaml) for Python, shell, YAML, Makefile and markdown | Badly formatted or risky code | 97 sessions | Enforced | 7 | Should | ✅ Keep |
| 31 | 🗑️ [Housekeeping hooks](../../../../.pre-commit-config.yaml), such as large files and whitespace | Clutter and merge markers in commits | Not tracked | Enforced | 6 | Could | ✅ Keep |
| 32 | 🧪 [Tests job](../../../../.github/workflows/ci.yml), including [rule size](../../../../tests/src/claude/test_rules_structure.py) | Broken scripts and hooks, and rules over 110 lines | Failed on 1 branch | Enforced | 8 | Must | ✅ Keep |
| 33 | 📦 [PR file limit](../../../../src/sh/git/git_validate_num_file_changes.sh) | PRs of over 20 files | Failed on 6 branches | Enforced | 7 | Should | ✅ Keep |
| 34 | 📏 [PR line limit](../../../../src/sh/git/git_validate_num_line_changes.sh) | PRs of over 200 lines | Failed on 1 branch | Reported | 5 | Could | ✅ Keep |
| 35 | 🧼 [Lint job](../../../../.github/workflows/ci.yml) | Commits that skipped the pre-commit hooks | Failed on 9 branches | Enforced | 8 | Must | ✅ Keep |
| 36 | 🎈 [Over-engineering](../../../../src/sh/git/git_validate_pr_growth.sh) | Rewrites that add over twice the lines they remove | Failed on 3 branches, and passed 1 of them once it gave a reason | Reported | 3 | Could | 🔧 Revise |
| 37 | 🚶 [Open PRs](../../../../src/sh/git/git_validate_open_prs.sh) | An author opening PRs faster than they're reviewed | Failed on 5 branches | Reported | 5 | Could | ✅ Keep |
| 38 | 🔖 [Skill versions](../../../../src/sh/git/git_validate_skill_versions.sh) | Skill changes with no version bump | Failed on 4 branches | Reported | 6 | Could | ✅ Keep |
| 39 | 🚥 [Risk level](../../../../src/sh/git/git_validate_risk_level.sh) | PRs that state no risk level, or high-risk ones with no decision record or reason for skipping it | Failed on 3 branches | Reported | 5 | Could | ✅ Keep |
| 40 | 🩺 [pip-audit](../../../../.github/workflows/pip_audit.yml), weekly | Known vulnerabilities in dependencies | Never | Reported | 6 | Should | ✅ Keep |
| 41 | 👤 [Code owners](../../../../.github/CODEOWNERS) | High-risk changes going unnoticed | Not tracked | Reported | 2 | Won't | 🔒 Keep (protected) |
| 42 | 🤖 [AI PR standards](../../../../.github/ai_pr_standards.md) and review status | Unneeded AI additions and unreviewed findings | Not tracked | Reported | 3 | Could | ✅ Keep |

The [Agent Skills spec check](../../../../.pre-commit-config.yaml), which blocks a commit when a skill breaks the open spec, isn't rated, since it was left out of the 2026-12-23 scoring.

## 🧪 How These Were Scored

- 🤖 **Scorers:** three Claude Sonnet readers, not people, rated every row but 43 and 44 on 2026-12-23, each in its own copy of `main` at `3a5a251` plus this page's tables.
- 🙈 **Cold:** they had no session context, and their copies left out the earlier verdicts and the protected files list.
- 🧮 **Median:** each rating is the middle of the three, with MoSCoW and verdicts ordered from best to worst as the key lists them.
- 🔁 **Second Run:** the first run was discarded, because some of the evidence it was given was out of date.
- 🔄 **Re-Rated Rows:** three new cold Sonnet readers re-rated rows 1, 6, 22 and 35 the same day, on `58a1e06` plus the `rm -rf` rules and required lint check. An earlier run was discarded, because its readers could see the old ratings.
- 🛠️ **Rows Re-Rated after Changes:** three new cold Sonnet readers re-rated rows 1, 3, 4, 7, 10, 11, 16, 20, 25 and 36 on 2026-12-29, on `28fc6fb` with every old rating removed. Three more re-rated row 19 the same way, once its masking changed, and another three re-rated row 7 once gitleaks scanned every commit in a PR and checked connection URLs, again once the row said only Python queries are checked, and again once PRs were scanned with the settings on `main`.
- 🆕 **Added Rows:** three new cold Sonnet readers rated rows 43 and 44 on 2026-12-29, on `71517c9` plus those rows, with every old rating removed. All three gave the same ratings.
