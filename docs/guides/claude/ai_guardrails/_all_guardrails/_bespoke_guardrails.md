# 🏠 Bespoke Guardrails

**Purpose:** the extra checks and instructions this repo adds to keep AI-written code easy to review and Claude under control, as part of [All Guardrails](../_all_guardrails.md).

Themes closest to the code come first, so a Must can rank low, and the most needed guardrails lead each theme. Every table uses the same terms:

- 🧩 **Under Each Name:** the file or setting behind the guardrail. A rule is text Claude is asked to follow, a skill is a step-by-step guide for one job, an agent is a helper Claude with limited tools, a hook is a script that runs as Claude works, and a check is a test GitHub runs.
- 💪 **Strength:** Enforced blocks the problem, Reminder sends Claude back up to 3 times and then lets it carry on, Reported flags it on a PR that can still merge, and Advisory is an instruction Claude could miss.
- 🎯 **MoSCoW:** how much this repo needs it, as a Must, Should, Could or Won't have (it's in place, but this repo doesn't need it yet).

## 📬 Reviewable PRs

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 1 | 📦 **20-file limit on each PR**<br>[`git_validate_num_file_changes`](../../../../../src/sh/git/git_validate_num_file_changes.sh) check | PRs that touch too many files to review properly | Enforced | Should |
| 2 | ✅ **Claude is sent back if the tests haven't passed**<br>[`hook_enforcement_done_checks`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) hook | Claude saying work is done when the tests failed or never ran | Reminder | Should |
| 3 | 👓 **AI reviewer that can't edit code**<br>[`code-reviewer`](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) agent | The reviewer changing the code it's judging | Enforced | Should |
| 4 | 📏 **Warning on PRs over 200 lines**<br>[`git_validate_num_line_changes`](../../../../../src/sh/git/git_validate_num_line_changes.sh) check | PRs with too many changes to review properly | Reported | Could |
| 5 | 🚥 **Risk level on each PR**<br>[`git_validate_risk_level`](../../../../../src/sh/git/git_validate_risk_level.sh) check | Authors not saying how much harm their change could do | Reported | Could |
| 6 | 🚶 **Warning over 6 open PRs per person**<br>[`git_validate_open_prs`](../../../../../src/sh/git/git_validate_open_prs.sh) check | PRs being opened faster than they can be reviewed | Reported | Could |

## 🗺️ Clear Plans and Right-Sized Code

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 7 | 🚦 **Go-ahead before big changes**<br>[`behaviour`](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) rule | Claude changing many files, or sending messages, without asking | Advisory | Must |
| 8 | 📋 **Plans must say why and what**<br>[`hook_enforcement_plan_sections`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) hook | Plans of 15 lines or more that leave out the reason or the scope | Enforced | Should |
| 9 | 🔍 **A second AI checks plans of 15 lines or more**<br>[`hook_enforcement_plan_review`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh) hook | Unclear plans, or ones claiming you agreed to something you didn't | Reminder | Should |
| 10 | 🧰 **Fixes that match the size of the problem**<br>[`proportionality_test`](../../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) rule | Building a new tool to solve a small problem | Advisory | Should |
| 11 | 🎈 **Bloated rewrite check**<br>[`git_validate_pr_growth`](../../../../../src/sh/git/git_validate_pr_growth.sh) check | Rewrites that add over twice the lines they remove, unless the PR says why | Reported | Could |

## 🪶 Lean Claude Setup

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 12 | 💰 **Cap on Claude's standing instructions**<br>[`claude_validate_always_on_budget`](../../../../../src/sh/claude_validate_always_on_budget.sh) check | So much text loading into every session that Claude misses some of it | Enforced | Should |
| 13 | 📐 **110-line limit on each rule file**<br>[`test_rules_structure`](../../../../../tests/src/claude/test_rules_structure.py) check | Instruction files too long to follow reliably | Enforced | Should |
| 14 | 🔖 **Version number on each skill**<br>[`git_validate_skill_versions`](../../../../../src/sh/git/git_validate_skill_versions.sh) check | Unnoticed changes to skills | Reported | Could |

## 🌙 Safe Automation

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 15 | 🌙 **Limits on the nightly run that updates Claude's rules**<br>[`claude_run_kaizen_nightly`](../../../../../src/sh/claude_run_kaizen_nightly.sh) script | Claude editing other files, leaking a secret or merging its own changes, while nobody is watching | Enforced | Must |
| 16 | 🌳 **Separate folder for each session**<br>[`hook_enforcement_worktree_edits`](../../../../../src/claude/hooks/git/hook_enforcement_worktree_edits.sh) hook | Two Claude sessions overwriting each other's work | Reminder | Should |
| 17 | 🔀 **Safe steps for opening a PR**<br>[`git-create-pr`](../../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) skill | Claude committing to `main`, overwriting history or including password files | Advisory | Should |
| 18 | 🌿 **Safe Git habits**<br>[`git`](../../../../../src/claude/rules/on_demand/01_standards/git.md) rule | Lost branches, and unrelated changes getting mixed together | Advisory | Should |
| 19 | 🔁 **Limits on unattended runs**<br>[`test_claude_run_limits`](../../../../../tests/src/test_claude_run_limits.py) check, plus rules on [loops](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turns](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | Scripts that start Claude with no limit on turns or time, so it could loop or overspend | Enforced | Should |
| 20 | 🎟️ **Fewest permissions needed**<br>[`permission_recommendations`](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) rule | Claude being allowed to do more than a task needs | Advisory | Could |

## 📣 Safe Publishing

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 21 | 🙋 **Approval before posting a PR review**<br>[`git-review-pr`](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) skill | Claude posting a review you haven't seen, or obeying instructions hidden in a PR | Advisory | Must |
| 22 | 📬 **Approval before creating pages or tickets**<br>[`confluence-create-page`](../../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [`jira-create-issue`](../../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) skills | Confluence pages and Jira tickets being created before you've seen them | Advisory | Should |
| 23 | 🔒 **Secret check on PR reviews**<br>[`git_review_pr_post`](../../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh) script | Passwords and API keys being posted in a review | Enforced | Should |
| 24 | 🙈 **Secrets masked in prompt reports**<br>[`capture_session_prompts`](../../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) script | Passwords being saved in a report of what you typed to Claude | Enforced | Should |
| 25 | ✍️ **AI writer that can't publish**<br>[`technical-writer`](../../../../../src/claude/agents/core/technical-writer/AGENT.md) agent | The AI that drafts PRs and pages publishing them itself | Enforced | Could |
