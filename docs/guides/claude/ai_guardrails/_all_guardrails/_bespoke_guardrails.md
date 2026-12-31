# 🏠 Bespoke Guardrails

**Purpose:** what this repo adds to the [common practice guardrails](_common_practice_guardrails.md), using its own scripts and instructions. The most needed come first in each theme. Claude can miss a guardrail that's only instructions or a skill, and [Known Gaps](../_known_gaps.md) lists what else gets through.

## 📬 Reviewable PRs

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 📦 **Block PRs of over 20 files** | [`git_validate_num_file_changes.sh`](../../../../../src/sh/git/git_validate_num_file_changes.sh) | Nobody reads a huge PR properly |
| ✅ **Remind Claude to run the tests before it finishes** | [`hook_enforcement_done_checks.sh`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) hook | Claude can say it's done when the tests never ran |
| 👓 **Use a reviewer that can't edit code** | [`code-reviewer`](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) agent | A reviewer shouldn't change what it's judging |
| 📏 **Warn on PRs of over 200 lines** | [`git_validate_num_line_changes.sh`](../../../../../src/sh/git/git_validate_num_line_changes.sh) | Small PRs get a real review, and long ones get skimmed |
| 🚥 **Ask authors to rate each PR's risk** | [`git_validate_risk_level.sh`](../../../../../src/sh/git/git_validate_risk_level.sh) | Reviewers know where to look hardest |
| 🚶 **Warn when someone has over 6 PRs ready for review** | [`git_validate_open_prs.sh`](../../../../../src/sh/git/git_validate_open_prs.sh) | AI opens PRs faster than people can review them |

## 🗺️ Clear Plans and Right-Sized Code

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 🚦 **Make Claude ask before big changes** | [`behaviour.md`](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) instructions | You steer the change before it spreads across files |
| 📋 **Send back long plans with no why or what** | [`hook_enforcement_plan_sections.sh`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) hook | You can't judge a plan that hides its reason or scope |
| 🔍 **Have a second AI check plans of 30 or more lines** | [`hook_enforcement_plan_review.sh`](../../../../../src/claude/hooks/02_preferences/hook_enforcement_plan_review.sh) hook, a [preference](../../../../../src/claude/README.md#-preferences) | A plan can claim you agreed to something you didn't |
| 🧰 **Match the fix to the size of the problem** | [`proportionality_test.md`](../../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) instructions | AI makes it easy to build a tool nobody needed |
| 🎈 **Warn when a rewrite makes code much longer** | [`git_validate_pr_growth.sh`](../../../../../src/sh/git/git_validate_pr_growth.sh) | A rewrite should rarely double the code |

## 🪶 Lean Claude Setup

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 💰 **Cap Claude's standing instructions** | [`claude_validate_always_on_budget.sh`](../../../../../src/sh/claude_validate_always_on_budget.sh) | The more Claude is told, the more it misses |
| 📐 **Keep each rule file to 110 lines** | [`test_rules_structure.py`](../../../../../tests/src/claude/test_rules_structure.py) | Long instructions are harder to follow reliably |
| 🔖 **Warn when a skill changes but its version doesn't** | [`git_validate_skill_versions.sh`](../../../../../src/sh/git/git_validate_skill_versions.sh) | A small edit to a skill can change how Claude works |

## 🌙 Safe Automation

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 🌙 **Limit the unattended run that improves Claude's instructions** | [`claude_run_kaizen_nightly.sh`](../../../../../src/sh/claude_run_kaizen_nightly.sh) | Nobody is watching, so it can only propose a change |
| 🌳 **Warn Claude before it edits the repo's main folder** | [`hook_enforcement_worktree_edits.sh`](../../../../../src/claude/hooks/02_preferences/hook_enforcement_worktree_edits.sh) hook, a [preference](../../../../../src/claude/README.md#-preferences) | Two sessions can overwrite each other's work |
| 🔀 **Open PRs in safe steps** | [`git-create-pr`](../../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) skill | Claude could commit a password file, or commit straight to `main` |
| 🌿 **Give Claude safe Git habits** | [`git.md`](../../../../../src/claude/rules/on_demand/01_standards/git.md) instructions | A careless delete can lose a whole branch |
| 🔁 **Limit scripts that start Claude** | [`test_claude_run_limits.py`](../../../../../tests/src/test_claude_run_limits.py), plus instructions on [loops](../../../../../src/claude/rules/on_demand/02_preferences/claude_loops_and_batches.md), a preference, and [turn limits](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | An unattended loop can run up a large bill |
| 🎟️ **Suggest only safe permissions** | [`permission_recommendations.md`](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) instructions | Each permission is one less chance to stop a mistake |

## 📣 Safe Publishing

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 🙋 **Approve each PR review before it posts** | [`git-review-pr`](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) skill, unless the [PR review preference](../../../../../src/claude/README.md#-preferences) is installed | It goes out under your name |
| 📬 **Approve pages and tickets before they're created** | [`confluence-create-page`](../../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [`jira-create-issue`](../../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) skills | Colleagues act on what they read there |
| 🔒 **Check PR reviews for secrets** | [`git_review_pr_post.sh`](../../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh) | A review can quote a password straight from the code |
| 🙈 **Hide secrets in reports of your prompts** | [`capture_session_prompts.py`](../../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py), a preference | People paste passwords into prompts |
| ✍️ **Use a writer that can't publish** | [`technical-writer`](../../../../../src/claude/agents/core/technical-writer/AGENT.md) agent | Writing a draft shouldn't include sending it |
