# 🪶 Bespoke Guardrails for the Claude Setup

How this repo keeps its Claude instructions short, and limits what Claude can do when it runs commands or works unattended. These 9 are part of the [bespoke guardrails](_bespoke_guardrails.md), which explains the **Kind** column. The most needed come first in each theme.

## 🪶 Lean Claude Setup

| Guardrail | Kind | Why it matters |
|---|---|---|
| 💰 **[Cap Claude's standing instructions](../../../../../src/sh/claude_validate_always_on_budget.sh)** | Script | The more Claude is told, the more it misses |
| 📐 **[Keep each rule file to 110 lines](../../../../../tests/src/claude/test_rules_structure.py)** | Test | Long instructions are harder to follow reliably |
| 🔖 **[Warn when a skill changes but its version doesn't](../../../../../src/sh/git/git_validate_skill_versions.sh)** | Script | A small edit to a skill can change how Claude works |

## 🌙 Safe Automation

| Guardrail | Kind | Why it matters |
|---|---|---|
| 🌙 **[Limit the unattended run that improves Claude's instructions](../../../../../src/sh/claude_run_kaizen_nightly.sh)** | Script | Nobody is watching, so it can only propose a change |
| 🌳 **[Warn Claude before it edits the repo's main folder](../../../../../src/claude/hooks/02_preferences/hook_enforcement_worktree_edits.sh)** | Hook, optional | Two sessions can overwrite each other's work |
| 🔀 **[Open PRs in safe steps](../../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md)** | Skill | Claude could commit a password file, or commit straight to `main` |
| 🌿 **[Give Claude safe Git habits](../../../../../src/claude/rules/on_demand/01_standards/git.md)** | Instructions | A careless delete can lose a whole branch |
| 🔁 **[Limit scripts that start Claude](../../../../../tests/src/test_claude_run_limits.py)** | Test, plus instructions on [loops](../../../../../src/claude/rules/on_demand/02_preferences/claude_loops_and_batches.md) (optional) and [turn limits](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | An unattended loop can run up a large bill |
| 🎟️ **[Suggest only safe permissions](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md)** | Instructions | Each permission is one less chance to stop a mistake |
