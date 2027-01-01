# 🏠 Bespoke Guardrails

The checks and instructions this repo adds to the [common practice guardrails](_common_practice_guardrails.md), to keep AI-written code safe and easy to review. Use these 25 as ideas for your own repo. The first two themes and the last are on this page, and the rest are on a [child page](_bespoke_claude_setup_guardrails.md):

| Theme | What can go wrong | Most needed guardrail |
|---|---|---|
| 📬 [Reviewable PRs](#-reviewable-prs) | PRs get too big or too many to review | Block PRs with too many files |
| 🗺️ [Clear Plans and Right-Sized Code](#️-clear-plans-and-right-sized-code) | Claude builds the wrong thing, or too much | Make Claude ask before big changes |
| 🪶 [Lean Claude Setup](_bespoke_claude_setup_guardrails.md#-lean-claude-setup) | Claude misses rules because there are too many | Cap Claude's standing instructions |
| 🌙 [Safe Automation](_bespoke_claude_setup_guardrails.md#-safe-automation) | Claude does damage while nobody is watching | Limit the unattended run that improves Claude's instructions |
| 📣 [Safe Publishing](#-safe-publishing) | Claude posts mistakes or secrets under your name | Approve each PR review before it posts |

Each guardrail links to the file behind it, with the most needed first. **Kind** is how it's built: Claude can miss one that's only instructions or a skill, and [Known Gaps](../_known_gaps.md) lists what else gets through. An **optional** one is a [preference](../../../../../src/claude/README.md#-preferences), which isn't installed by default.

## 📬 Reviewable PRs

[Design Guards](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) lists the limit each script checks.

| Guardrail | Kind | Why it matters |
|---|---|---|
| 📦 **[Block PRs with too many files](../../../../../src/sh/git/git_validate_num_file_changes.sh)** | Script | Nobody reads a huge PR properly |
| ✅ **[Remind Claude to run the tests before it finishes](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh)** | Hook | Claude can say it's done when the tests never ran |
| 👓 **[Use a reviewer that can't edit code](../../../../../src/claude/agents/core/code-reviewer/AGENT.md)** | Agent | A reviewer shouldn't change what it's judging |
| 📏 **[Warn on PRs that change too many lines](../../../../../src/sh/git/git_validate_num_line_changes.sh)** | Script | Small PRs get a real review, and long ones get skimmed |
| 🚥 **[Ask authors to rate each PR's risk](../../../../../src/sh/git/git_validate_risk_level.sh)** | Script | Reviewers know where to look hardest |
| 🚶 **[Warn when someone has too many PRs ready for review](../../../../../src/sh/git/git_validate_open_prs.sh)** | Script | AI opens PRs faster than people can review them |

## 🗺️ Clear Plans and Right-Sized Code

| Guardrail | Kind | Why it matters |
|---|---|---|
| 🚦 **[Make Claude ask before big changes](../../../../../src/claude/rules/always_on/01_standards/behaviour.md)** | Instructions | You steer the change before it spreads across files |
| 📋 **[Send back long plans with no why or what](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh)** | Hook | You can't judge a plan that hides its reason or scope |
| 🔍 **[Have a second AI check plans of 30 or more lines](../../../../../src/claude/hooks/02_preferences/hook_enforcement_plan_review.sh)** | Hook, optional | A plan can claim you agreed to something you didn't |
| 🧰 **[Match the fix to the size of the problem](../../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md)** | Instructions | AI makes it easy to build a tool nobody needed |
| 🎈 **[Warn when a rewrite makes code much longer](../../../../../src/sh/git/git_validate_pr_growth.sh)** | Script | A rewrite should rarely double the code |

## 📣 Safe Publishing

| Guardrail | Kind | Why it matters |
|---|---|---|
| 🙋 **[Approve each PR review before it posts](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md)** | Skill, unless the optional PR review preference is installed | It goes out under your name |
| 📬 **Approve pages and tickets before they're created** | Skills for [Confluence](../../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [Jira](../../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) | Colleagues act on what they read there |
| 🔒 **[Check PR reviews for secrets](../../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh)** | Script in a skill | A review can quote a password straight from the code |
| 🙈 **[Hide secrets in reports of your prompts](../../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py)** | Script in a skill, optional | People paste passwords into prompts |
| ✍️ **[Use a writer that can't publish](../../../../../src/claude/agents/core/technical-writer/AGENT.md)** | Agent | Writing a draft shouldn't include sending it |
