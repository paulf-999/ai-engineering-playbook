# 🏗️ Repo Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

What to fix next in this repo, a shared Claude Code setup, from its latest review on 2027-01-01. Scored out of 10, where 10 is best, it got **6/10 for bloat** and **7/10 for over-engineering**.

| Section | What it tells you |
|---|---|
| 🎯 [Current Findings](#-current-findings) | The 4 fixes to consider, most-raised first |
| 📊 [Scores](#-scores) | Each theme's score, and what it rests on |
| 💬 [Component Feedback](#-component-feedback) | Which rules, hooks, skills and checks helped or went unused |

## 🎯 Current Findings

Three independent AI reviewers, called readers here, scored the repo. Findings are ranked by how many of them raised each one, and those only one reader raised are left out:

| Finding | Raised by | Where |
|---|---|---|
| 1️⃣ **Correct or slim the table of test verdicts**, which says it covers each test file but lists 19 of 46 | All 3 | [`governance_audit.md`](../governance_audit.md) |
| 2️⃣ **State each repeated fact once and link to it**, starting with what the plan review and done checks hooks do, the PR size limits and the risk levels | All 3 | [`hooks/README.md`](../../../src/claude/hooks/README.md), [`_workflow.md`](../../../docs/target_architecture/architecture/_workflow.md), [`getting_started.md`](../../../docs/guides/getting_started.md) |
| 3️⃣ **Delete 7 files nothing needs**: two plans already built, and a `.gitkeep` in a folder with other content | 2 | [`claude_change_plans/`](../../../docs/decisions/claude_change_plans/), `docs/other/` |
| 4️⃣ **Simplify the done checks hook**, whose 240 lines parse shell commands to see which checks ran | 2 | [`hook_enforcement_done_checks.sh`](../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) |

**Left Out:** all three readers proposed deleting `governance_audit.md`, which the maintainer has declined, so finding 1 only corrects or slims it.

## 📊 Scores

Each theme scores ✅ 2, 🟡 1 or ❌ 0, as the [repo rubric](../quality_rubrics/_repo.md) defines.

### 🎈 Bloat: 6/10

| Theme | Score | What it rests on |
|---|---|---|
| ⚖️ **Proportionality** | ✅ 2 | 104 support files against 205 product files |
| 🧾 **Evidence of need** | ❌ 0 | 7 files nothing needed (2 or fewer to 7 across readers), all in finding 3 |
| 🎯 **Single source** | ❌ 0 | 6 repeated facts (6 or 7 across readers), led by finding 2 |
| 📦 **Always-on headroom** | ✅ 2 | About 3,730 tokens loaded in every session, against a 4,000 limit |
| 🚧 **Placeholders** | ✅ 2 | None |

### 🏗️ Over-Engineering: 7/10

| Theme | Score | What it rests on |
|---|---|---|
| 🔗 **Cross-file consistency** | 🟡 1 | 3 contradictions (2 to 5 across readers), such as when a plan is committed: [`_workflow.md`](../../../docs/target_architecture/architecture/_workflow.md) gives two cases and the [change plans page](../../../docs/decisions/claude_change_plans/README.md) one |
| 🔁 **Upkeep cost** | ✅ 2 | 5 of the last 50 commits (10%) went on upkeep |
| 🗃️ **Process weight** | ✅ 2 | 14 `maintenance/` files, 7% of product files |
| 🪜 **Simplest mechanism** | 🟡 1 | 3 checks heavier than they need to be (3 or 4 across readers), led by findings 1 and 4 |
| 🔮 **Built for today** | 🟡 1 | 3 features built before they're needed (2 or fewer to 4 across readers), led by handing a plan to another builder |

- 🧾 **Closest Call:** evidence of need turns on the two built plans. The change plans page mentions them without a link, and one reader said counting that as a use would lift the theme to ✅ 2.

## 💬 Component Feedback

A component is one part of the setup, such as a rule, hook, skill or check. Those that helped are listed, with their evidence, in [Components That Helped](_components_that_helped.md).

The skills count covers every session in this repo since 2026-11-22. The worktree edits hook's is a sample of 7 sessions, and the plan review hook's comes from its log. Unused parts stay, as the [protected files](../../protected_files.md) page explains:

| Component | Result | Evidence |
|---|---|---|
| 🧰 [`skills/`](../../../src/claude/skills/) | Unused | `claude-capture-session-prompts`, `jira-create-issue`, `confluence-create-page` and the new `daily-focus` never ran outside tests |
| 🌳 [Worktree edits hook](../../../src/claude/hooks/02_preferences/hook_enforcement_worktree_edits.sh) | Helped and hindered | Of 7 sessions checked, it protected another session's changes in 1. In at least 4 it flagged the session's own edits or personal settings |
| 🔍 [Plan review hook](../../../src/claude/hooks/02_preferences/hook_enforcement_plan_review.sh) | Helped and hindered | Sent 25 drafts back since 2026-12-31, but none of the 21 plans ran out of rounds, and 20 then passed |

**Missed Rules:** [`find_missed_rules.py`](../../../src/py/find_missed_rules.py) reported one miss since the last review, for `markdown_readers.md`. It wasn't a real failure, as the rule was installed after that session had opened its files.

## 🧮 How It Was Scored

- 📍 **Version:** `main` at `433ca7c`.
- 🧊 **Readers:** each ran as `claude -p --safe-mode` on Sonnet in its own fresh clone, with past results deleted. Their commands show none opened those results in git history.
- 📐 **Median:** each judged theme takes the middle score, since single readers differ. The five measured themes come from a separate run of the rubric's commands, which matched all three readers.
- 💬 **Session Logs:** readers saw only logs that never mention this audit, so the usage counts come from a separate search of all of them.
- 🎫 **Not Covered:** the separate check of each rule and test.

## 🔄 Updating This Page

- 📊 **Scores and Findings:** replace them each run, as earlier runs are in git history. Leave out items on the protected files page.
- ⚠️ **Unused and Hindered:** replace these rows each run, and delete a Hindered row, for a component that got in the way, once its fix merges.
- 🎫 **Tests and Rules:** check these against [their own checklists](../quality_rubrics/_repo.md#-rules-and-tests-checklists), with findings going to GitHub issues.
