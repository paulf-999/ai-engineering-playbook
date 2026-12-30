# 🗺️ Planning and Checks

**Purpose:** the ratings for the guardrails that aim to get your go-ahead before work starts, and to check it before it's called done, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

## 🌍 Common Practice

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🚦 [Behaviour rule](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) | Large changes, or messages sent, without your go-ahead | In all 39 past sessions where Claude's edit tools changed 5 or more repo files, you'd approved a plan or answered a question first, though not always about that change. Edits by shell command and messages sent aren't tracked | Advisory | 4 | Must | 📉 Not Doing Enough |
| 2 | 🔄 [SDLC workflow rule](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | Building before you approve the plan | An A/B eval case covers swapped approaches | Advisory | 6 | Must | ✅ Keep |
| 3 | ✅ [Done checks hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) | Finishing without running the repo's checks | 20 sessions, before it also covered committed work, new files, failed or skipped checks, files a shell command names, and every worktree the session changed, and stopped counting checks a command only mentioned, or whose failure a pipe or later command could hide. In live tests with `make test; git status`, Claude reran a passing check properly after one nudge in all 3 sessions, and was sent back 3 times over a failing one before the user was told | Reminder | 6 | Should | 🔧 Revise |

## 🏠 This Repo's Own

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 4 | 📋 [Plan sections hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Long plans with no Intent or Spec | 49 sessions | Enforced | 7 | Should | ✅ Keep |
| 5 | 🔍 [Plan review hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh) | Unclear plans, or ones hiding a decision or claiming one you never made | Blocked 131 of 200 reviews at its old bar of 10 out of 10. It now blocks below 8, or below 10 for decisions, and never on writing style alone. In live tests of the check on agreed decisions, it named the made-up one in all 14 plans given one, and wrongly named none in 17 unaltered runs | Reminder | 6 | Should | 🔧 Revise |
