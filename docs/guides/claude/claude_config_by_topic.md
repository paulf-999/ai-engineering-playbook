# 🗺️ Rules by Topic

**Purpose:** every rule for one topic, such as security, and when each loads, for anyone finding or changing one. Use it instead of searching `always_on/`, `path_scoped/` and `on_demand/` separately.

| Topic | Covers |
|---|---|
| 🔄 [Workflow and Planning](#-workflow-and-planning) | Planning, reporting and unattended runs |
| 🔐 [Security](#-security) | Secrets, secure code and permissions |
| 🧠 [Claude Config Authoring](#-claude-config-authoring) | Adding or naming rules, skills, hooks and agents, and changing settings |
| 🧪 [Testing](#-testing) | When and how to test |
| 🌿 [Git and PRs](#-git-and-prs) | Commits, branches and reviews |
| ✏️ [Writing and Docs](#️-writing-and-docs) | Style, layout and audience |
| 📛 [Naming](#-naming) | Names and dates |

**Order:** topics are ranked by how much they matter to someone maintaining the config, and technology style guides are left out.

**Three Kinds:** always-on rules load every session, though some install only with `PREFERENCES=1`, and path-scoped ones when Claude reads a matching file. The rest are on-demand, read only when a rule or hook points to them.

## 🔄 Workflow and Planning

| File | When it loads |
|---|---|
| 🔄 [ai_sdlc_workflow.md](../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | Every session |
| 🪜 [ai_sdlc_stages.md](../../../src/claude/rules/on_demand/01_standards/ai_sdlc_stages.md) | Before work on an SDLC stage |
| 🛡️ [behaviour.md](../../../src/claude/rules/always_on/01_standards/behaviour.md) | Every session |
| 📤 [claude_saved_plans.md](../../../src/claude/rules/on_demand/02_preferences/claude_saved_plans.md) | When writing a plan |
| 📐 [claude_plan_file_layouts.md](../../../src/claude/rules/on_demand/02_preferences/claude_plan_file_layouts.md) | Before saving `spec.md` or `plan.md`, or working out the measures |
| 🗂️ [claude_working_files.md](../../../src/claude/rules/always_on/02_preferences/claude_working_files.md) | Every session, if installed with `PREFERENCES=1` |
| 📌 [claude_plan_github_issues.md](../../../src/claude/rules/on_demand/01_standards/claude_plan_github_issues.md) | Before asking for a plan's approval or building unattended, in a repo with `.github/ISSUE_TEMPLATE/claude_plan.md` |
| ✅ [claude_task_reporting.md](../../../src/claude/rules/on_demand/01_standards/conduct/claude_task_reporting.md) | Before saying a task is done |
| 🧰 [claude_working_habits.md](../../../src/claude/rules/always_on/02_preferences/claude_working_habits.md) | Every session, if installed with `PREFERENCES=1` |
| 🤖 [claude_loops_and_batches.md](../../../src/claude/rules/on_demand/02_preferences/claude_loops_and_batches.md) | Before proposing a loop, unattended run or trial of a change |
| 🙈 [claude_blind_reviews.md](../../../src/claude/rules/on_demand/02_preferences/claude_blind_reviews.md) | Before a blind review or naming several files |
| 📏 [proportionality_test.md](../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) | Before proposing or approving a new script, tool, hook or pipeline, or when asked if a change is over-engineered |
| ⏱️ [claude_turn_limits.md](../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | When setting turn caps for `claude -p` or another unattended run |

## 🔐 Security

| File | When it loads |
|---|---|
| 🔐 [security.md](../../../src/claude/rules/always_on/01_standards/security.md) | Every session |
| 🛡️ [code_security.md](../../../src/claude/rules/path_scoped/01_standards/code_security.md) | Reading `.py`, `.sh`, `.sql`, `.tf` or `.tfvars` files |
| 🔑 [permission_recommendations.md](../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | Before recommending a permission or allowlist change |

## 🧠 Claude Config Authoring

| File | When it loads |
|---|---|
| 🧭 [guiding_principles.md](../../../src/claude/rules/on_demand/01_standards/claude_config/guiding_principles.md) | Before proposing a rule, skill, hook, import, setting or memory note |
| 🏷️ [claude_naming_patterns.md](../../../src/claude/rules/on_demand/01_standards/claude_config/claude_naming_patterns.md) | Before naming a new rule, skill, agent or config folder |
| 🔑 [permission_recommendations.md](../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | Before recommending a permission or allowlist change |

## 🧪 Testing

| File | When it loads |
|---|---|
| 🧪 [path_scoped/01_standards/testing.md](../../../src/claude/rules/path_scoped/01_standards/testing.md) | Reading `.py`, `.sh` or dbt model `.sql` files |
| 📋 [on_demand/01_standards/testing.md](../../../src/claude/rules/on_demand/01_standards/testing.md) | Before writing or reviewing a test |

## 🌿 Git and PRs

| File | When it loads |
|---|---|
| 🌿 [git.md](../../../src/claude/rules/on_demand/01_standards/git.md) | Before any git command, or when the worktree hook blocks an edit |
| 🔍 [claude_pr_review.md](../../../src/claude/rules/always_on/02_preferences/claude_pr_review.md) | Every session, if installed with `PREFERENCES=1` |
| 🔁 [claude_pr_review_loop.md](../../../src/claude/rules/on_demand/02_preferences/claude_pr_review_loop.md) | Before running `git-create-pr` |

## ✏️ Writing and Docs

| File | When it loads |
|---|---|
| ✏️ [claude_writing_style.md](../../../src/claude/rules/always_on/02_preferences/claude_writing_style.md) | Every session, if installed with `PREFERENCES=1` |
| 📝 [claude_output_format.md](../../../src/claude/rules/always_on/02_preferences/claude_output_format.md) | Every session, if installed with `PREFERENCES=1` |
| 🧱 [claude_markdown_style.md](../../../src/claude/rules/on_demand/02_preferences/claude_markdown_style.md) | Before writing or restructuring a markdown doc |
| 👤 [markdown_readers.md](../../../src/claude/rules/path_scoped/01_standards/markdown_readers.md) | Reading `.md` files |
| 👥 [audience_and_depth.md](../../../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth.md) | Before writing for people outside the repo, such as a Confluence page, ticket or email |
| 👥 [audience_and_depth_team_conventions.md](../../../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth_team_conventions.md) | Before setting a page's depth for this team's audiences |

## 📛 Naming

| File | When it loads |
|---|---|
| 📛 [naming_standards.md](../../../src/claude/rules/always_on/01_standards/naming_standards.md) | Every session |
| 📅 [datetime.md](../../../src/claude/rules/on_demand/style_guides/utilities/datetime.md) | When writing a date or time into a name, code or log |
| 📅 [datetime_team_conventions.md](../../../src/claude/rules/on_demand/style_guides/utilities/datetime_team_conventions.md) | Before writing a date into a filename or human-facing document |

## ℹ️ About This Map

This page is never installed. It lists parent files only, since each parent links its own `_` child files. A test fails when a parent rule is missing, except the style guides.
