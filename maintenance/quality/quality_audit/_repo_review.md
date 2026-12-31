# 🏗️ Repo Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

What to fix next in this repo, a shared Claude Code setup, from its latest review on 2026-11-22. Scored so that 10 means none of the problem, it got **9/10 for bloat** and **9/10 for over-engineering**. It lost one point for facts repeated across files and one for files that contradict each other.

| Section | What it tells you |
|---|---|
| 🎯 [Current Findings](#-current-findings) | The 3 fixes to make, most-raised first |
| 📊 [Scores](#-scores) | Each theme's score, and what it rests on |
| 💬 [Component Feedback](#-component-feedback) | Which rules, hooks, skills and checks helped or went unused |

## 🎯 Current Findings

Three independent AI reviewers, called readers here, scored the repo. Findings are ranked by how many of them raised each one:

| Finding | Raised by | Where |
|---|---|---|
| 1️⃣ **Keep the checks for changing Claude's config in one file**, not restated in 3 | All 3 | [`guiding_principles.md`](../../../src/claude/rules/on_demand/01_standards/claude_config/guiding_principles.md), [`01_principles.md`](../../../docs/target_architecture/design_principles/01_principles.md), [`02_evaluation_criteria.md`](../../../docs/target_architecture/design_principles/02_evaluation_criteria.md) |
| 2️⃣ **Drop `YES=1`**, which skips the install's confirmation. Readers found it serves provisioning scripts the repo doesn't have | 2 | [`claude_install_config.sh`](../../../src/sh/claude_install_config.sh), the [`Makefile`](../../../Makefile) and 2 tests |
| 3️⃣ **State `PREFERENCES=0` once**, the install option that leaves out personal preferences | 2 | [`_rule_classification.md`](../../../docs/guides/claude/authoring_guide/_rule_classification.md) and the rules READMEs |

**Declined:** all three also proposed cutting or folding [`governance_audit.md`](../governance_audit.md). It stays, though slimming its hand-kept Tests table is still open.

## 📊 Scores

Each theme scores ✅ 2, 🟡 1 or ❌ 0, as the [repo rubric](../quality_rubrics/_repo.md) defines.

### 🎈 Bloat: 9/10

| Theme | Score | What it rests on |
|---|---|---|
| ⚖️ **Proportionality** | ✅ 2 | 55 support files against 178 product files |
| 🧾 **Evidence of need** | ✅ 2 | No count recorded, but it met the rubric's pass mark |
| 🎯 **Single source** | 🟡 1 | 4 to 7 repeated facts, led by findings 1 and 3 |
| 📦 **Always-on headroom** | ✅ 2 | About 2,890 tokens loaded in every session, under the 2,900 ceiling |
| 🚧 **Placeholders** | ✅ 2 | None |

### 🏗️ Over-Engineering: 9/10

| Theme | Score | What it rests on |
|---|---|---|
| 🔗 **Cross-file consistency** | 🟡 1 | 2 to 4 contradictions, with examples below |
| 🔁 **Upkeep cost** | ✅ 2 | 8 of the last 50 commits (16%) went on upkeep |
| 🗃️ **Process weight** | ✅ 2 | 7 `maintenance/` files besides the audit |
| 🪜 **Simplest mechanism** | ✅ 2 | No count recorded, but it met the rubric's pass mark |
| 🔮 **Built for today** | ✅ 2 | No count recorded, but it met the rubric's pass mark |

Examples include:

- 📄 **`protected_files.md`:** its further-reading row.
- 🔢 **`governance_audit.md`:** its test counts.
- ⚖️ **`02_evaluation_criteria.md`:** its trial rule, against "unused isn't a reason to cut".

## 💬 Component Feedback

A component is one part of the setup, such as a rule, hook, skill or check. Those that helped are listed, with their evidence, in [Components That Helped](_components_that_helped.md).

The latest feedback, from [#489](https://github.com/paulf-999/ai-engineering-playbook/pull/489), lists two areas going unused and none that got in the way. Both were kept, since the [protected files](../../protected_files.md) page says unused isn't a reason to cut:

| Unused | Evidence |
|---|---|
| 📚 [`rules/on_demand/`](../../../src/claude/rules/on_demand/) | Installed copies were read mainly when a hook pointed to them |
| 🧰 [`skills/`](../../../src/claude/skills/) | `claude-capture-session-prompts`, `jira-create-issue` and `confluence-create-page` never ran, and `git-review-pr` ran 1 to 3 times |

## 🧮 How It Was Scored

- 📍 **Version:** `main` at `acebd07`, after the fixes in [#481](https://github.com/paulf-999/ai-engineering-playbook/pull/481) to [#486](https://github.com/paulf-999/ai-engineering-playbook/pull/486).
- 🧊 **Readers:** each ran as `claude -p --safe-mode` in its own fresh clone.
- 📐 **Median:** each theme takes the middle score, since single readers swung from 5 to 10 contradictions between runs. Their totals were 9, 8 and 9 for bloat, and 10, 9 and 9 for over-engineering.

## 🔄 Updating This Page

- 📊 **Scores and Findings:** replace them each run, as earlier runs are in git history. Leave out items on the protected files page.
- ⚠️ **Unused and Hindered:** replace these rows each run, and delete a Hindered row, for a component that got in the way, once its fix merges.
- 🎫 **Tests and Rules:** check these against [their own checklists](../quality_rubrics/_repo.md#-rules-and-tests-checklists), with findings going to GitHub issues.
