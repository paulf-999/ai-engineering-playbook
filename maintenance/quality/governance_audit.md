# 🏛️ Governance Audit

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

This audit asks whether each recurring review and test file in this repo prevents a real problem, or only adds process. The latest run, on 2026-11-18 with tests added by 2026-11-21, covered 23 of them: **keep 22 and slim 1**. Three of the 22 are "kept by decision", meaning the maintainer had already chosen to keep them. The team also has one finding to decide on.

| Section | What it tells you |
|---|---|
| 🎯 [Points to Act On](#-points-to-act-on) | The one item to slim, and the finding for the team |
| 🔁 [Recurring Reviews and Measures](#-recurring-reviews-and-measures) | What each of the 4 prevents, and the evidence |
| 🧪 [Tests](#-tests) | What each of the 19 test files protects, and how often it failed |
| 🔎 [How It Was Judged](#-how-it-was-judged) | Where the evidence came from |

## 🎯 Points to Act On

- ✂️ **Slim the "Two Sessions, Not One" Rule:** retire a part only when two sessions show it got in the way.
- 📸 **The Snapshot Convention Scored Lowest:** in the blind review of the [outcome runs](../../docs/other/rules_evidence/rules_measured.md#-does-the-dbt-work-get-better), all 3 reviewers gave the snapshot built to the [team's convention](../../src/claude/rules/path_scoped/style_guides/dbt_team_conventions.md#-snapshots) 2 out of 5. They called the extra `dim_` model, the `check` strategy and the `WAREHOUSE` schema over-built. The reviewers didn't know the team's reasons, so the convention is left unchanged.

## 🔁 Recurring Reviews and Measures

| Item | Problem it prevents | Evidence and verdict |
|---|---|---|
| 🗓️ [Review every 20 tasks or 4 weeks](../../docs/target_architecture/design_principles/01_principles.md#-numbers-and-tests) | Parts that don't pay building up | ✅ Keep. At the run, the repo was 18 days old and had had 6 reviews, so the cadence hadn't yet applied |
| 🚩 [Two sessions, not one](../../docs/target_architecture/design_principles/01_principles.md#-numbers-and-tests) | Cutting a part on one bad session | ✂️ Slim. Never applied, and the maintainer has overruled its "or if it's unused" half |
| 📏 [Component feedback and tokens](../../docs/target_architecture/architecture/_measures.md) | Reviews with no evidence | ✅ Keep. Recorded in the [repo review](quality_audit/_repo_review.md#-component-feedback), and the source of most of this page's evidence |
| 📄 `ai_sdlc_workflow.md` and `CLAUDE.md` | Not assessed | 🔒 Kept by decision, and not assessed |

## 🧪 Tests

All 19 are kept, judged against the [keep or delete criteria](../../tests/README.md#️-which-tests-to-keep). A session is one Claude Code conversation in which at least one of the file's tests failed. A count of 0 is no reason to drop a test that guards a core promise.

| Test file | What it protects | Evidence |
|---|---|---|
| 📐 [Rules structure](../../tests/src/claude/test_rules_structure.py) | Rule size, pointers and folder placement | 19 tests, failed in 11 sessions |
| 📦 [Install config](../../tests/src/sh/test_claude_install_config.py) | Install, upgrade, uninstall, backups and preferences | 28 tests, failed in 9 sessions |
| ✅ [Done checks hook](../../tests/src/claude/hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py) | Stopping once to run the repo's checks | 10 tests, failed in 1 session |
| 📋 [Plan sections hook](../../tests/src/claude/hooks/ai_sdlc_workflow/test_hook_enforcement_plan_sections.py) | Blocking plans with no Intent or Spec | 5 tests, failed in 0 sessions |
| 🌳 [Worktree edits hook](../../tests/src/claude/hooks/02_preferences/test_hook_enforcement_worktree_edits.py) | Blocking a first edit in the main folder | 7 tests, failed in 0 sessions |
| 💸 [Context-cost report](../../tests/src/sh/test_claude_report_context_cost.py) | An accurate token report | 5 tests, failed in 1 session, kept by decision |
| 💰 [Always-on budget](../../tests/src/sh/test_claude_validate_always_on_budget.py) | The token cap and what counts towards it | 5 tests, failed in 1 session |
| 🧱 [Script structure](../../tests/src/sh/test_script_structure.py) | Every script follows the bash template | 3 tests, failed in 1 session |
| 🧰 [Shell utils](../../tests/src/sh/test_shell_utils.py) | The shared shell helpers, tested once | 5 tests, failed in 0 sessions |
| 🌿 [Branch name](../../tests/src/sh/git/test_git_validate_branch_name.py) | Valid and invalid names, and a detached HEAD | 4 tests, failed in 0 sessions |
| 📏 [PR file count](../../tests/src/sh/git/test_git_validate_num_file_changes.py) | Both sides of the file limit, generated files and the `oversized-pr` skip | 7 tests, failed in 0 sessions |
| 🎯 [Trigger evals runner](../../tests/src/py/test_claude_run_trigger_evals.py) | Scenario selection, config copy and grading | 4 tests, failed in 0 sessions |
| 🧠 [Behaviour evals runner](../../tests/src/py/test_claude_run_behaviour_evals.py) | Scenario selection, scratch repo setup and transcripts | 4 tests, failed in 0 sessions |
| ⚖️ [Rule evals runner](../../tests/src/py/test_claude_run_rule_evals.py) | Case loading, repo preparation and the verdict margin | 5 tests, failed in 0 sessions |
| 🔐 [Review PR secret check](../../tests/src/claude/skills/_git_skills/git-review-pr/test_git_review_pr_secret_check.py) | Stopping secrets without echoing them, and posting clean comments | 6 tests, failed in 0 sessions |
| 🗒️ [Capture session prompts](../../tests/src/claude/skills/_claude_skills/claude-capture-session-prompts/test_capture_session_prompts.py) | One date's prompts, masked secrets, no overwrite | 4 tests, failed in 0 sessions |
| 🛠️ [Makefile](../../tests/test_makefile.py) | `make deps` installs only into a virtualenv | 4 tests, failed in 0 sessions |
| 🧩 [Evals common](../../tests/src/py/test_claude_evals_common.py) | The shared eval helpers: config copy, scratch repos and transcripts | 6 tests, not searched |
| 📖 [README evals runner](../../tests/src/py/test_claude_run_readme_evals.py) | The reader brief, tally and pass bar | 3 tests, not searched, kept by decision |

## 🔎 How It Was Judged

An external review asked whether each part of this repo's process prevents a real problem. This run, against `main` at `3f966a8`, used the sources below, and earlier runs are in git history:

- 🏗️ **CI Run History:** for what fired.
- 💬 **Session Transcripts:** a search of 132, counting those that hold an item's failure message, so the figures are approximate.
- ➕ **Later Additions:** the tests were added on 2026-11-19 from a search of 152 transcripts, and the last 3 on 2026-11-21 without one.

Claude's hooks, rules, skills and agents are ranked by need on the pages linked from [AI Guardrails](../../docs/guides/claude/ai_guardrails.md).
