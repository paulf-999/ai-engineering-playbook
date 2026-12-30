# 🏠 Bespoke Guardrails

**Purpose:** what this repo adds to the [common practice guardrails](_common_practice_guardrails.md), using its own scripts and instructions. The most needed come first in each theme.

## 📬 Reviewable PRs

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 1 | 📦 **Block PRs of over 20 files** | • The check fails if a PR changes over 20 files, not counting generated ones<br>• It blocks the merge, unless the PR has a label allowing an exception | • PRs too big to review properly | CI/CD job<br>[See it](../../../../../src/sh/git/git_validate_num_file_changes.sh) |
| 2 | ✅ **Make Claude run the tests before it finishes** | • If Claude tries to finish before the tests named in your `CLAUDE.md` file pass, a script tells it to keep working<br>• After 3 attempts, Claude can finish and you get a warning | • Claude saying work is done when the tests failed<br>• Tests never being run | Claude hook<br>[See it](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) |
| 3 | 👓 **Use a reviewer that can't edit code** | • A separate Claude reviews the code when you ask<br>• It can read files but not change them | • The reviewer changing the code it's judging | Claude agent<br>[See it](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) |
| 4 | 📏 **Warn on PRs of over 200 lines** | • The check fails if a PR adds and removes over 200 lines in total, not counting generated files<br>• The PR can still merge, and a label allows exceptions | • PRs too long to review properly | CI/CD job<br>[See it](../../../../../src/sh/git/git_validate_num_line_changes.sh) |
| 5 | 🚥 **Ask authors to rate each PR's risk** | • The author ticks Low, Medium or High on the PR<br>• The check fails if they don't tick exactly one, or tick High without a decision record or a reason for having none<br>• The PR can still merge | • Reviewers not knowing which PRs need the most care | CI/CD job<br>[See it](../../../../../src/sh/git/git_validate_risk_level.sh) |
| 6 | 🚶 **Warn when someone has over 6 open PRs** | • Their six oldest PRs pass the check, and any newer ones fail until an older one merges or closes<br>• Drafts don't count, and the PR can still merge | • PRs opening faster than people can review them | CI/CD job<br>[See it](../../../../../src/sh/git/git_validate_open_prs.sh) |

## 🗺️ Clear Plans and Right-Sized Code

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 7 | 🚦 **Make Claude ask before big changes** | • Claude is told to explain any change to several files, then wait for your go-ahead<br>• It's told to show you anything written for others before sending it<br>• It's only told, so it could miss one | • Claude changing many files without asking<br>• Claude contacting people without asking | Claude instructions<br>[See it](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) |
| 8 | 📋 **Send back long plans that skip the why or the what** | • A script checks each plan of 15 lines or more<br>• It sends Claude back if there's no section for the reason or for what will change | • Approving a plan with no clear reason or scope | Claude hook<br>[See it](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) |
| 9 | 🔍 **Have a second AI check long plans** | • A separate Claude scores each plan of 15 lines or more<br>• It makes Claude rewrite a weak plan, up to twice, before you see it | • Unclear plans<br>• Plans claiming you agreed to something you didn't | Claude hook<br>[See it](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh) |
| 10 | 🧰 **Match the fix to the size of the problem** | • Claude is told to measure a problem before building anything<br>• It's told to try a setting or an existing tool before writing code<br>• It's only told, so it could miss one | • New tools built for small problems | Claude instructions<br>[See it](../../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) |
| 11 | 🎈 **Warn when a rewrite makes code much longer** | • The check fails if a PR removes 20 or more lines from a file and adds over twice as many<br>• The PR can still merge, and a line in it starting `Over-engineering reason:` clears the check | • Needlessly complex rewrites | CI/CD job<br>[See it](../../../../../src/sh/git/git_validate_pr_growth.sh) |

## 🪶 Lean Claude Setup

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 12 | 💰 **Cap Claude's standing instructions** | • Some instructions load every time Claude starts<br>• The check fails if they go over a set size, which blocks the merge | • Claude missing instructions because there are too many | CI/CD job<br>[See it](../../../../../src/sh/claude_validate_always_on_budget.sh) |
| 13 | 📐 **Keep each rule file to 110 lines** | • Rule files hold instructions Claude follows, and a test fails if one is longer<br>• That blocks the merge | • Files too long for Claude to follow reliably | Test, run by CI/CD<br>[See it](../../../../../tests/src/claude/test_rules_structure.py) |
| 14 | 🔖 **Give each Claude skill a version number** | • The check fails if a PR changes a skill without raising its version<br>• The PR can still merge | • Changes to skills going unnoticed | CI/CD job<br>[See it](../../../../../src/sh/git/git_validate_skill_versions.sh) |

## 🌙 Safe Automation

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 15 | 🌙 **Limit the unattended run that improves Claude's instructions** | • You can schedule a nightly script, where Claude drafts one new instruction from your recent feedback<br>• It can only edit instruction files, and a draft holding a secret is thrown away<br>• If a test shows the instruction helps, it opens a draft PR for a person to decide on | • Claude editing other files unsupervised<br>• Claude leaking a secret | Script<br>[See it](../../../../../src/sh/claude_run_kaizen_nightly.sh) |
| 16 | 🌳 **Warn Claude before it edits the repo's main folder** | • A script stops Claude's first edit there, and tells it to use its own copy if another session may be working in the repo<br>• It only stops Claude once, so a second try goes through | • Two sessions overwriting each other's work | Claude hook<br>[See it](../../../../../src/claude/hooks/git/hook_enforcement_worktree_edits.sh) |
| 17 | 🔀 **Open PRs in safe steps** | • Claude is told to work on a branch, never on `main`<br>• It's told to leave out files likely to hold passwords<br>• It's only told, so it could miss one | • Commits straight to `main`<br>• Password files ending up on GitHub | Claude skill<br>[See it](../../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) |
| 18 | 🌿 **Give Claude safe Git habits** | • Claude is told to check whether an open PR changes the same files<br>• It's told to check a branch is merged before deleting it<br>• It's only told, so it could miss one | • Lost branches<br>• Clashing changes | Claude instructions<br>[See it](../../../../../src/claude/rules/on_demand/01_standards/git.md) |
| 19 | 🔁 **Limit scripts that start Claude** | • A test fails if a script starts Claude without a limit on either its steps or its running time<br>• That blocks the merge | • Claude running for hours with nobody watching<br>• Overspending | Test, run by CI/CD<br>[Test](../../../../../tests/src/test_claude_run_limits.py), [Loops](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md), [Turn limits](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) |
| 20 | 🎟️ **Suggest only safe permissions** | • You ask Claude which actions it could do without checking with you<br>• It's told to suggest only safe ones, such as reading files<br>• It's only told, so it could miss one | • Claude being allowed to do more than it needs | Claude instructions<br>[See it](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) |

## 📣 Safe Publishing

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 21 | 🙋 **Approve each PR review before it posts** | • Claude is told to show you the full review and wait for a yes<br>• It's told to ignore instructions hidden in the PR<br>• It's only told, so it could miss one | • Reviews posted before you've seen them<br>• Claude being tricked by a PR | Claude skill<br>[See it](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) |
| 22 | 📬 **Approve pages and tickets before they're created** | • Claude is told to show you each Confluence page or Jira ticket first<br>• It's told to wait for a yes<br>• It's only told, so it could miss one | • Pages and tickets created before you've seen them | Claude skill<br>[Confluence](../../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md), [Jira](../../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) |
| 23 | 🔒 **Check PR reviews for secrets** | • A script scans each review for common types of password and API key<br>• It refuses to post one if it finds any, but can't check a review posted another way | • Passwords and API keys being posted on GitHub | Script<br>[See it](../../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh) |
| 24 | 🙈 **Hide secrets in reports of your prompts** | • Claude can save a report of what you typed to it that day<br>• A script hides common types of password and API key before saving it | • Passwords being saved in a report | Script<br>[See it](../../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) |
| 25 | ✍️ **Use a writer that can't publish** | • A separate Claude drafts PR descriptions and pages<br>• It can write files but has no way to publish them | • The AI that writes a draft also publishing it | Claude agent<br>[See it](../../../../../src/claude/agents/core/technical-writer/AGENT.md) |
