# 🏛️ Governance Audit

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** the latest verdict on each recurring review and test file: the problem it prevents, the evidence that it fired or helped, and whether to keep, slim or drop it. The verdicts on guards and hooks are in [AI Guardrails](../../docs/guides/ai_guardrails.md).

An external review asked whether each part of this repo's process prevents a real problem, or only adds process. This run, on 2026-11-18 against `main` at `3f966a8`, gathered each item's evidence from the CI run history and a search of 132 session transcripts. A transcript count is the number of sessions holding the item's failure message, so the figures are approximate. The tests were added on 2026-11-19 from a search of 152 transcripts, and the last 3 on 2026-11-21 without one, and the kaizen reminder tests on the same day, after #419. Earlier runs are in git history.

## ⚖️ Verdict Totals

How many of the 24 recurring reviews and test files in this audit got each verdict.

| Verdict | Items |
|---|---|
| ✅ **Keep** | 20 |
| 🔒 **Keep (decided)** | 3 |
| ✂️ **Slim** | 1 |

"Keep (decided)" marks an item the maintainer has already chosen to keep, so this audit records its evidence without re-proposing it.

## 🔁 Recurring Reviews and Measures

| # | Item | Problem it prevents | Evidence it fired or helped | Verdict |
|---|---|---|---|---|
| 13 | 🗓️ [Review every 20 tasks or 4 weeks](../../docs/target_architecture/design_principles/01_principles.md#-numbers-and-tests) | Parts that don't pay building up | The repo is 18 days old and has had 6 reviews, so the cadence hasn't yet applied | ✅ Keep |
| 14 | 🚩 [Two sessions, not one](../../docs/target_architecture/design_principles/01_principles.md#-numbers-and-tests) | Cutting a part on one bad session | Never applied, and the maintainer has overruled its "or if it's unused" half | ✂️ Slim: retire a part only when two sessions show it got in the way |
| 15 | 📏 [Component feedback and tokens](../../docs/target_architecture/architecture/_measures.md) | Reviews with no evidence | Recorded in the [repo review](quality_audit/_repo_review.md#-component-feedback), and the source of most of this page's evidence | ✅ Keep |
| 16 | 📄 `ai_sdlc_workflow.md` and `CLAUDE.md` | Not assessed | Not assessed | 🔒 Keep (decided) |

## 🧪 Tests

Each test file is judged against the [keep or delete criteria](../../tests/README.md#-which-tests-to-keep). The count is the number of sessions where one of its tests failed, and a count of 0 is no reason to drop a test that guards a core promise.

| # | Test file | What it protects | Tests | Sessions failed | Verdict |
|---|---|---|---|---|---|
| 17 | 📐 [Rules structure](../../tests/src/claude/test_rules_structure.py) | Rule size, pointers and folder placement | 19 | 11 | ✅ Keep |
| 18 | 📦 [Install config](../../tests/src/sh/test_claude_install_config.py) | Install, upgrade, uninstall, backups and preferences | 28 | 9 | ✅ Keep |
| 19 | ✅ [Done checks hook](../../tests/src/claude/hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py) | Stopping once to run the repo's checks | 10 | 1 | ✅ Keep |
| 20 | 📋 [Plan sections hook](../../tests/src/claude/hooks/ai_sdlc_workflow/test_hook_enforcement_plan_sections.py) | Blocking plans with no Intent or Spec | 5 | 0 | ✅ Keep |
| 21 | 🌳 [Worktree edits hook](../../tests/src/claude/hooks/git/test_hook_enforcement_worktree_edits.py) | Blocking a first edit in the main folder | 7 | 0 | ✅ Keep |
| 22 | 💡 [Kaizen reminder hook](../../tests/src/claude/hooks/claude_kaizen/test_hook_reminder_kaizen_due.py) | Nudging only once 5 feedback notes are new since a run | 4 | 0 | ✅ Keep |
| 23 | 💸 [Context-cost report](../../tests/src/sh/test_claude_report_context_cost.py) | An accurate token report | 5 | 1 | 🔒 Keep (decided) |
| 24 | 💰 [Always-on budget](../../tests/src/sh/test_claude_validate_always_on_budget.py) | The 3,000-token cap and what counts towards it | 5 | 1 | ✅ Keep |
| 25 | 🧱 [Script structure](../../tests/src/sh/test_script_structure.py) | Every script follows the bash template | 3 | 1 | ✅ Keep |
| 26 | 🧰 [Shell utils](../../tests/src/sh/test_shell_utils.py) | The shared shell helpers, tested once | 5 | 0 | ✅ Keep |
| 27 | 🌿 [Branch name](../../tests/src/sh/git/test_git_validate_branch_name.py) | Valid and invalid names, and a detached HEAD | 4 | 0 | ✅ Keep |
| 28 | 📏 [PR file count](../../tests/src/sh/git/test_git_validate_num_file_changes.py) | Both sides of the file limit, generated files and the `oversized-pr` skip | 7 | 0 | ✅ Keep |
| 30 | 🎯 [Trigger evals runner](../../tests/src/py/test_claude_run_trigger_evals.py) | Scenario selection, config copy and grading | 4 | 0 | ✅ Keep |
| 31 | 🧠 [Behaviour evals runner](../../tests/src/py/test_claude_run_behaviour_evals.py) | Scenario selection, scratch repo setup and transcripts | 4 | 0 | ✅ Keep |
| 32 | ⚖️ [Rule evals runner](../../tests/src/py/test_claude_run_rule_evals.py) | Case loading, repo preparation and the verdict margin | 5 | 0 | ✅ Keep |
| 33 | 🔐 [Review PR secret check](../../tests/src/claude/skills/_git_skills/git-review-pr/test_git_review_pr_secret_check.py) | Catching secrets without echoing them | 3 | 0 | ✅ Keep |
| 34 | 🗒️ [Capture session prompts](../../tests/src/claude/skills/_claude_skills/claude-capture-session-prompts/test_capture_session_prompts.py) | One date's prompts, masked secrets, no overwrite | 4 | 0 | ✅ Keep |
| 35 | 🛠️ [Makefile](../../tests/test_makefile.py) | `make deps` installs only into a virtualenv | 4 | 0 | ✅ Keep |
| 36 | 🧩 [Evals common](../../tests/src/py/test_claude_evals_common.py) | The shared eval helpers: config copy, scratch repos and transcripts | 6 | Not searched | ✅ Keep |
| 37 | 📖 [README evals runner](../../tests/src/py/test_claude_run_readme_evals.py) | The reader brief, tally and pass bar | 3 | Not searched | 🔒 Keep (decided) |

## 🎯 Findings for the Team

Points this run raised outside the reviews and tests, for the team to decide rather than to cut:

1. 📸 **The Snapshot Convention Scored Lowest:** in the blind review of the [outcome runs](../../docs/examples/dbt/dbt_outcomes_measured.md), all 3 reviewers gave the snapshot built to the [team's convention](../../src/claude/rules/path_scoped/style_guides/dbt_team_conventions.md#-snapshots) 2 out of 5. They called the extra `dim_` model, the `check` strategy and the `WAREHOUSE` schema over-built. The reviewers didn't know the team's reasons, so the convention is left unchanged.
