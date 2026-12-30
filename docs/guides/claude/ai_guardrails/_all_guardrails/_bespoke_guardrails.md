# 🏠 Bespoke Guardrails

**Purpose:** the guardrails specific to this repo, starting with the 13 ranked by how directly they help AI-written code follow best practice, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

## 🏆 Ranked by Theme

The first three themes act on the code or the plan behind it. The last two protect Claude's own setup and unattended runs, so a Must can rank low.

| Rank | Theme | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | 📬 Reviewable PRs | 📦 [PR file limit](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | PRs of over 20 files | Not counted | Enforced | – | Should | – |
| 2 | 📬 Reviewable PRs | 📏 [PR line limit](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | PRs of over 200 lines | Not counted | Reported | – | Could | – |
| 3 | 📬 Reviewable PRs | 🚥 [Risk level](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | PRs that don't say how much harm they could do | Not counted | Reported | – | Could | – |
| 4 | 📬 Reviewable PRs | 🚶 [Open PRs limit](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | An author opening PRs faster than they're reviewed | Not counted | Reported | – | Could | – |
| 5 | ✂️ Right-Sized Code | 🧰 [Proportionality rule](../../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) | Heavy fixes for small problems | Read in 4 sessions since 2026-12-03. In tests, Claude avoided a needless script in 20 of 20 runs with it, and 13 of 20 without | Advisory | 5 | Should | ✅ Keep |
| 6 | ✂️ Right-Sized Code | 🎈 [Over-engineering check](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | Rewrites that add over twice the lines they remove, with no reason given | Not counted | Reported | – | Could | – |
| 7 | 🗺️ Clear Plans | 📋 [Plan sections hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Long plans with no Intent or Spec | 49 sessions | Enforced | 7 | Should | ✅ Keep |
| 8 | 🗺️ Clear Plans | 🔍 [Plan review hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh) | Unclear plans, or ones hiding a decision or claiming one you never made | Blocked 131 of 200 reviews at its old bar of 10 out of 10. It now blocks below 8, or below 10 for decisions, and never on writing style alone. In live tests of the check on agreed decisions, it named the made-up one in all 14 plans given one, and wrongly named none in 17 unaltered runs | Reminder | 6 | Should | 🔧 Revise |
| 9 | 🪶 Lean Claude Setup | 💰 [Always-on budget](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | Too much text loading into every Claude session | Not counted | Enforced | – | Should | – |
| 10 | 🪶 Lean Claude Setup | 📐 [Rule size](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | Claude rules of over 110 lines | Not counted | Enforced | – | Should | – |
| 11 | 🪶 Lean Claude Setup | 🔖 [Skill versions](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | Skills changing with no new version number | Not counted | Reported | – | Could | – |
| 12 | 🌙 Safe Automation | 🌙 [Nightly kaizen limits](../../../../../src/sh/claude_run_kaizen_nightly.sh) | An unattended run editing other files, leaking a secret or merging | In live tests, refused edits outside the rules and reads outside its folders | Enforced | 8 | Must | ✅ Keep |
| 13 | 🌙 Safe Automation | 🙈 [Prompt log masking](../../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) | Secrets written to a prompt report | Not tracked. In tests, masked common key formats, password-like values, including after a flag such as `--password`, passwords in connection URLs and `curl -u` logins, and bearer tokens. It changed none of 6,760 real prompts by mistake | Enforced | 5 | Should | ✅ Keep |

## 🧰 Other Bespoke Guardrails

These aren't ranked against the table above, and run from Must to Could have.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 14 | 🙋 [Review approval](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) | Posting unseen reviews, or obeying text in a PR | Not tracked | Advisory | 6 | Must | ✅ Keep |
| 15 | 🌳 [Worktree edits hook](../../../../../src/claude/hooks/git/hook_enforcement_worktree_edits.sh) | Two sessions editing the same files | 41 sessions | Reminder | 6 | Should | ✅ Keep |
| 16 | 🔀 [Create-PR limits](../../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) | Commits to `main`, force-pushes and staged secret files | Not tracked | Advisory | 5 | Should | ✅ Keep |
| 17 | 📬 [Confluence](../../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [Jira](../../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) approval | Pages or tickets created before you see them | Not tracked | Advisory | 5 | Should | 📉 Not Doing Enough |
| 18 | 🔒 [Review secret check](../../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh) | Posting a secret in a PR comment | On 2026-12-29, posted 8 reviews and refused 1, a false alarm over sample text | Enforced | 6 | Should | ✅ Keep |
| 19 | ✍️ [Technical writer with no shell](../../../../../src/claude/agents/core/technical-writer/AGENT.md) | A drafting agent publishing its own text | Its tool list has no shell tool | Enforced | 8 | Could | ✅ Keep |
