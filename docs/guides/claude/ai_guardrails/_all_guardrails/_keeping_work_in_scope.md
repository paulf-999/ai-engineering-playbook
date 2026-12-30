# 🎯 Keeping Work in Scope

**Purpose:** the ratings for the guardrails that keep code, fixes, agents and unattended runs to the job they were given, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

## 🌍 Common Practice

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔁 [Loop](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turn](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) limits, with a [test](../../../../../tests/src/test_claude_run_limits.py) | Unattended runs that loop or overspend | Loop rule read in 17 sessions, turn rule in 7. The test fails when a scripted run has no limit | Enforced | 5 | Should | ✅ Keep |
| 2 | ✂️ [Minimum code instruction](../../../../../src/claude/CLAUDE.md) | Code, options and abstractions nobody asked for | Loads in every session, but its effect isn't tracked | Advisory | 4 | Should | ✅ Keep |
| 3 | 👓 [Read-only code reviewer](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) | A reviewer editing the code it judges | Its tool list has no edit or shell tool | Enforced | 9 | Should | ✅ Keep |
| 4 | ✍️ [Technical writer with no shell](../../../../../src/claude/agents/core/technical-writer/AGENT.md) | A drafting agent publishing its own text | Its tool list has no shell tool | Enforced | 8 | Could | ✅ Keep |

## 🏠 This Repo's Own

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 5 | 🧰 [Proportionality rule](../../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) | Heavy fixes for small problems | Read in 4 sessions since 2026-12-03. In tests, Claude avoided a needless script in 20 of 20 runs with it, and 13 of 20 without | Advisory | 5 | Should | ✅ Keep |
| 6 | 🌙 [Nightly kaizen limits](../../../../../src/sh/claude_run_kaizen_nightly.sh) | An unattended run editing other files, leaking a secret or merging | In live tests, refused edits outside the rules and reads outside its folders | Enforced | 8 | Must | ✅ Keep |
