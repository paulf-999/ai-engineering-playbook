# 🏗️ Repo Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

What to fix next in this repo, a shared Claude Code setup, from its latest review on 2027-01-01. Scored out of 10, where 10 is best, it got **7/10 for bloat** and **8/10 for over-engineering**. Bloat would be 6/10 under the scoring page's old [token limit](#-how-it-was-scored).

| Section | What it tells you |
|---|---|
| 🎯 [Current Findings](#-current-findings) | The 3 fixes to consider, most-raised first |
| 📊 [Scores](#-scores) | Each theme's score, and what it rests on |
| 💬 [Component Feedback](#-component-feedback) | Which rules, hooks, skills and checks helped or went unused |

## 🎯 Current Findings

Three independent AI reviewers, called readers here, scored the repo. Findings are ranked by how many of them raised each one:

| Finding | Raised by | Where |
|---|---|---|
| 1️⃣ **Drop the plugin version of `/claude-kaizen`**, the skill that turns repeated corrections into rules. It ships copies of 4 repo files | All 3 | [`plugins/claude-kaizen/`](../../../plugins/claude-kaizen/), [`marketplace.json`](../../../.claude-plugin/marketplace.json) |
| 2️⃣ **Slim the table of test verdicts**, which covers 19 of 46 test files | All 3 | [`governance_audit.md`](../governance_audit.md) |
| 3️⃣ **Delete files nothing needs**: a script only its test uses, and three `.gitkeep` files in folders with other content | All 3 | [`find_missed_rules.py`](../../../src/py/find_missed_rules.py), `.claude/`, `docs/other/`, `plugins/` |

**Left Out:** all three readers proposed deleting `governance_audit.md`, which the maintainer has declined, so finding 2 only slims it. One proposed fewer themes or rounds for the plan review hook, which has a second Claude score each plan, but [its latest results](#-component-feedback) support keeping both.

## 📊 Scores

Each theme scores ✅ 2, 🟡 1 or ❌ 0, as the [repo rubric](../quality_rubrics/_repo.md) defines.

### 🎈 Bloat: 7/10

| Theme | Score | What it rests on |
|---|---|---|
| ⚖️ **Proportionality** | ✅ 2 | 103 support files against 197 product files |
| 🧾 **Evidence of need** | 🟡 1 | 4 files nothing needs, in finding 3 |
| 🎯 **Single source** | 🟡 1 | 4 repeated facts (3 to 6 across readers), led by finding 1 |
| 📦 **Always-on headroom** | 🟡 1 | About 3,997 tokens loaded in every session, against a 4,000 limit |
| 🚧 **Placeholders** | ✅ 2 | None |

### 🏗️ Over-Engineering: 8/10

| Theme | Score | What it rests on |
|---|---|---|
| 🔗 **Cross-file consistency** | ✅ 2 | 1 or 2 contradictions, within the 2 allowed |
| 🔁 **Upkeep cost** | ✅ 2 | 6 of the last 50 commits (12%) went on upkeep |
| 🗃️ **Process weight** | ✅ 2 | 14 `maintenance/` files, 7% of product files |
| 🪜 **Simplest mechanism** | 🟡 1 | 3 checks heavier than they need to be (2 to 4 across readers), led by finding 2 |
| 🔮 **Built for today** | 🟡 1 | 3 features built before they're needed (2 or 3 across readers), such as the plugin marketplace and check settings for other repos |

## 💬 Component Feedback

A component is one part of the setup, such as a rule, hook, skill or check. Those that helped are listed, with their evidence, in [Components That Helped](_components_that_helped.md).

The skills result covers every session since 2026-11-22, and the hook's comes from its log. Unused parts stay, as the [protected files](../../protected_files.md) page explains:

| Component | Result | Evidence |
|---|---|---|
| 🧰 [`skills/`](../../../src/claude/skills/) | Unused | `claude-capture-session-prompts`, `jira-create-issue` and `confluence-create-page` never ran |
| 🔍 [Plan review hook](../../../src/claude/hooks/02_preferences/hook_enforcement_plan_review.sh) | Helped and hindered | Up to 2026-12-29, 71 of 99 plans ran out of rounds. Since its pass mark was eased on 2026-12-30, none of the 15 from 2026-12-31 has |

## 🧮 How It Was Scored

- 📍 **Version:** `main` at `b24014a`.
- 🧊 **Readers:** each ran as `claude -p --safe-mode` in its own fresh clone.
- 📦 **Token Limit:** always-on headroom was scored against today's 4,000-token limit, with full marks up to 3,900. The rubric still says 3,000.
- 📐 **Median:** each theme takes the middle score, since single readers differ. Two couldn't measure upkeep, so that score comes from the third and a separate run of the rubric's commands.
- 🎫 **Not Covered:** the separate check of each rule and test.

## 🔄 Updating This Page

- 📊 **Scores and Findings:** replace them each run, as earlier runs are in git history. Leave out items on the protected files page.
- ⚠️ **Unused and Hindered:** replace these rows each run, and delete a Hindered row, for a component that got in the way, once its fix merges.
- 🎫 **Tests and Rules:** check these against [their own checklists](../quality_rubrics/_repo.md#-rules-and-tests-checklists), with findings going to GitHub issues.
