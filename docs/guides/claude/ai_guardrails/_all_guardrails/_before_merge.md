# 🔀 Before Merge

**Purpose:** the ratings for the checks a change meets between commit and merge, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

Pre-commit hooks run on each commit, though `--no-verify` skips them. CI is the set of checks GitHub runs on each PR, and only rows 23 to 25, 34, 35 and 37, and row 7's secret scan, can block a merge or push there.

CI failure counts run from 2026-11-04 to 2026-12-29, and session counts up to 2026-12-23.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 23 | 🏰 `protect_main` ruleset: PRs only | Direct pushes, force-pushes and deletion of `main`, with no bypass | Not tracked | Enforced | 9 | Must | ✅ Keep |
| 24 | 🚧 `protect_main` ruleset: required checks | Merging while the tests, lint, PR file limit or secret scan fail | Not tracked | Enforced | 9 | Must | ✅ Keep |
| 25 | 🕵️ GitHub push protection | Pushing a known type of secret | Not tracked | Enforced | 8 | Must | ✅ Keep |
| 26 | 🏠 [No commits to `main`](../../../../../.pre-commit-config.yaml) | Local commits on `main` | 26 sessions | Enforced | 7 | Could | ✅ Keep |
| 27 | 🌱 [Branch name](../../../../../src/sh/git/git_validate_branch_name.sh) | Branches that break the naming rules | 47 sessions | Enforced | 8 | Could | ✅ Keep |
| 28 | 🏷️ [Commit message](../../../../../.pre-commit-config.yaml) | Messages that aren't Conventional Commits | 7 sessions | Enforced | 5 | Could | 🔧 Revise |
| 29 | 🔏 [Private key check](../../../../../.pre-commit-config.yaml) | Committing a private key | Never | Enforced | 7 | Should | ✅ Keep |
| 30 | 💰 [Always-on budget](../../../../../src/sh/claude_validate_always_on_budget.sh) | Too much text loading into every session | 24 sessions | Enforced | 8 | Should | ✅ Keep |
| 31 | 💸 [Context-cost report](../../../../../src/sh/claude_report_context_cost.sh) | A stale token report | Rewrites and stages the report itself | Reported | 4 | Won't | 🔒 Keep (protected) |
| 32 | 🧹 [Linters](../../../../../.pre-commit-config.yaml) for Python, shell, YAML, Makefile and markdown | Badly formatted or risky code | 97 sessions | Enforced | 7 | Should | ✅ Keep |
| 33 | 🗑️ [Housekeeping hooks](../../../../../.pre-commit-config.yaml), such as large files and whitespace | Clutter and merge markers in commits | Not tracked | Enforced | 6 | Could | ✅ Keep |
| 34 | 🧪 [Tests job](../../../../../.github/workflows/ci.yml), including [rule size](../../../../../tests/src/claude/test_rules_structure.py) | Broken scripts and hooks, and rules over 110 lines | Failed on 3 branches | Enforced | 8 | Must | ✅ Keep |
| 35 | 📦 [PR file limit](../../../../../src/sh/git/git_validate_num_file_changes.sh) | PRs of over 20 files | Failed on 6 branches | Enforced | 7 | Should | ✅ Keep |
| 36 | 📏 [PR line limit](../../../../../src/sh/git/git_validate_num_line_changes.sh) | PRs of over 200 lines | Failed on 7 branches | Reported | 5 | Could | ✅ Keep |
| 37 | 🧼 [Lint job](../../../../../.github/workflows/ci.yml) | Commits that skipped the pre-commit hooks | Failed on 10 branches | Enforced | 8 | Must | ✅ Keep |
| 38 | 🎈 [Over-engineering](../../../../../src/sh/git/git_validate_pr_growth.sh) | Rewrites that add over twice the lines they remove | Failed on 4 branches, not counting a demo, and passed 2 of them once they gave a reason | Reported | 3 | Could | 🔧 Revise |
| 39 | 🚶 [Open PRs](../../../../../src/sh/git/git_validate_open_prs.sh) | An author opening PRs faster than they're reviewed | Failed on 6 branches | Reported | 5 | Could | ✅ Keep |
| 40 | 🔖 [Skill versions](../../../../../src/sh/git/git_validate_skill_versions.sh) | Skill changes with no version bump | Failed on 4 branches | Reported | 6 | Could | ✅ Keep |
| 41 | 🚥 [Risk level](../../../../../src/sh/git/git_validate_risk_level.sh) | PRs that state no risk level, or high-risk ones with no decision record or reason for skipping it | Failed on 4 branches | Reported | 5 | Could | ✅ Keep |
| 42 | 🩺 [pip-audit](../../../../../.github/workflows/pip_audit.yml), weekly and on PRs that change `requirements.txt` | Known vulnerabilities in dependencies | Never | Reported | 6 | Should | ✅ Keep |
| 43 | 👤 [Code owners](../../../../../.github/CODEOWNERS) | High-risk changes going unnoticed | Not tracked | Reported | 2 | Won't | 🔒 Keep (protected) |
| 44 | 🤖 [AI PR standards](../../../../../.github/ai_pr_standards.md) and review status | Unneeded AI additions and unreviewed findings | Not tracked | Reported | 3 | Could | ✅ Keep |

The [Agent Skills spec check](../../../../../.pre-commit-config.yaml), which blocks a commit when a skill breaks the open spec, isn't rated, since it was left out of the 2026-12-23 scoring. It skips the `claude-kaizen` skill, which uses a Claude Code field the spec doesn't have.
