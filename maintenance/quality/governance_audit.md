# 🏛️ Governance Audit

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** the latest verdict on each recurring review, and on 19 test files judged in November 2026: the problem it prevents, the evidence that it fired or helped, and whether to keep, slim or drop it. Use it before proposing to cut one, and judge any other test file against the [keep or delete criteria](../../tests/README.md#️-which-tests-to-keep). Claude's hooks, rules, skills and agents are ranked by need on the pages linked from [AI Guardrails](../../docs/guides/claude/ai_guardrails.md).

| Section | What it covers |
|---|---|
| 🎯 [What Needs a Decision](#-what-needs-a-decision) | The open point |
| ⚖️ [Verdict Totals](#️-verdict-totals) | Items per verdict |
| 🔁 [Recurring Reviews and Measures](#-recurring-reviews-and-measures) | 4 verdicts |
| 🧪 [Tests](#-tests) | 19 verdicts |
| 🔎 [How It Was Run](#-how-it-was-run) | Dates and evidence |

## 🎯 What Needs a Decision

- 📸 **The Snapshot Convention Scored Lowest:** in the blind review of the [outcome runs](../../docs/other/rules_evidence/rules_measured.md#-does-the-dbt-work-get-better), all 3 reviewers gave the snapshot built to the [team's convention](../../src/claude/rules/path_scoped/style_guides/dbt_team_conventions.md#-snapshots) 2 out of 5. They called the extra `dim_` model, the `check` strategy and the `WAREHOUSE` schema over-built. The reviewers didn't know the team's reasons, so the convention is left unchanged.

## ⚖️ Verdict Totals

How many of the 23 recurring reviews and test files in this audit got each verdict.

| Verdict | Items |
|---|---|
| ✅ **Keep** | 20 |
| 🔒 **Keep (decided)** | 3 |

"Keep (decided)" marks an item the maintainer has already chosen to keep, so this audit records its evidence without re-proposing it.

## 🔁 Recurring Reviews and Measures

| Item | Problem it prevents | Evidence it fired or helped | Verdict |
|---|---|---|---|
| 🗓️ [Review every 20 tasks or 4 weeks](../../docs/target_architecture/design_principles/01_principles.md#-numbers-and-tests) | Parts that don't pay building up | The repo is 18 days old and has had 6 reviews, so the cadence hasn't yet applied | ✅ Keep |
| 🚩 [Two sessions, not one](../../docs/target_architecture/design_principles/01_principles.md#-numbers-and-tests) | Cutting a part on one bad session | Never applied | ✅ Keep |
| 📏 [Component feedback and tokens](../../docs/target_architecture/architecture/_measures.md) | Reviews with no evidence | Recorded in the [repo review](quality_audit/_repo_review.md#-component-feedback), and the source of most of this page's evidence | ✅ Keep |
| 📄 `ai_sdlc_workflow.md` and `CLAUDE.md` | Not assessed | Not assessed | 🔒 Keep (decided) |

## 🧪 Tests

Each test file here was judged against the keep or delete criteria. The count is the number of sessions where one of its tests failed, and a count of 0 is no reason to drop a test that guards a core promise.

| Test file | What it protects | Tests | Sessions failed | Verdict |
|---|---|---|---|---|
| 📐 [Rules structure](../../tests/src/claude/test_rules_structure.py) | Rule size, pointers and folder placement | 19 | 11 | ✅ Keep |
| 📦 [Install config](../../tests/src/sh/test_claude_install_config.py) | Install, upgrade, uninstall, backups and preferences | 28 | 9 | ✅ Keep |
| ✅ [Done checks hook](../../tests/src/claude/hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py) | Stopping once to run the repo's checks | 10 | 1 | ✅ Keep |
| 📋 [Plan sections hook](../../tests/src/claude/hooks/ai_sdlc_workflow/test_hook_enforcement_plan_sections.py) | Blocking plans with no Intent or Spec | 5 | 0 | ✅ Keep |
| 🌳 [Worktree edits hook](../../tests/src/claude/hooks/02_preferences/test_hook_enforcement_worktree_edits.py) | Blocking a first edit in the main folder | 7 | 0 | ✅ Keep |
| 💸 [Context-cost report](../../tests/src/sh/test_claude_report_context_cost.py) | An accurate token report | 5 | 1 | 🔒 Keep (decided) |
| 💰 [Always-on budget](../../tests/src/sh/test_claude_validate_always_on_budget.py) | The token cap and what counts towards it | 5 | 1 | ✅ Keep |
| 🧱 [Script structure](../../tests/src/sh/test_script_structure.py) | Every script follows the bash template | 3 | 1 | ✅ Keep |
| 🧰 [Shell utils](../../tests/src/sh/test_shell_utils.py) | The shared shell helpers, tested once | 5 | 0 | ✅ Keep |
| 🌿 [Branch name](../../tests/src/sh/git/test_git_validate_branch_name.py) | Valid and invalid names, and a detached HEAD | 4 | 0 | ✅ Keep |
| 📏 [PR file count](../../tests/src/sh/git/test_git_validate_num_file_changes.py) | Both sides of the file limit, generated files and the `oversized-pr` skip | 7 | 0 | ✅ Keep |
| 🎯 [Trigger evals runner](../../tests/src/py/test_claude_run_trigger_evals.py) | Scenario selection, config copy and grading | 4 | 0 | ✅ Keep |
| 🧠 [Behaviour evals runner](../../tests/src/py/test_claude_run_behaviour_evals.py) | Scenario selection, scratch repo setup and transcripts | 4 | 0 | ✅ Keep |
| ⚖️ [Rule evals runner](../../tests/src/py/test_claude_run_rule_evals.py) | Case loading, repo preparation and the verdict margin | 5 | 0 | ✅ Keep |
| 🔐 [Review PR secret check](../../tests/src/claude/skills/_git_skills/git-review-pr/test_git_review_pr_secret_check.py) | Stopping secrets without echoing them, and posting clean comments | 6 | 0 | ✅ Keep |
| 🗒️ [Capture session prompts](../../tests/src/claude/skills/_claude_skills/claude-capture-session-prompts/test_capture_session_prompts.py) | One date's prompts, masked secrets, no overwrite | 4 | 0 | ✅ Keep |
| 🛠️ [Makefile](../../tests/test_makefile.py) | `make deps` installs only into a virtualenv | 4 | 0 | ✅ Keep |
| 🧩 [Evals common](../../tests/src/py/test_claude_evals_common.py) | The shared eval helpers: config copy, scratch repos and transcripts | 6 | Not searched | ✅ Keep |
| 📖 [README evals runner](../../tests/src/py/test_claude_run_readme_evals.py) | The reader brief, tally and pass bar | 3 | Not searched | 🔒 Keep (decided) |

## 🔎 How It Was Run

- 🎯 **Question:** an external review asked whether each part of this repo's process prevents a real problem, or only adds process.
- 📅 **Evidence:** this run, on 2026-11-18 against `main` at `3f966a8`, gathered each item's evidence from the CI run history and a search of 132 session transcripts.
- 🔢 **Transcript Count:** the number of sessions holding the item's failure message, so the figures are approximate.
- 🧪 **Later Additions:** the tests were added on 2026-11-19 from a search of 152 transcripts, and the last 3 on 2026-11-21 without one. Earlier runs are in git history.
