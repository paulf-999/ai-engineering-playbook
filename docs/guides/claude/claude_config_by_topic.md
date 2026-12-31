# 🗺️ Rules by Topic

Find every Claude rule in this repo on one topic, such as security, and see when Claude loads each one. It's for anyone changing or checking the rules, and saves searching their three folders separately: `always_on/` loads in every session, `path_scoped/` when Claude reads a matching file, and `on_demand/` when another rule points Claude to it.

| Topic | What its rules cover |
|---|---|
| 🔄 [Workflow and Planning](#-workflow-and-planning) | Planning, saving and reporting work |
| 🔐 [Security](#-security) | Untrusted content, secrets and permissions |
| 🧠 [Claude Config Authoring](#-claude-config-authoring) | Adding or naming a rule, skill or hook |
| 🧪 [Testing](#-testing) | Writing and reviewing tests |
| 🌿 [Git and PRs](#-git-and-prs) | Git commands and PR reviews |
| ✏️ [Writing and Docs](#️-writing-and-docs) | Style, layout and audience |
| 📛 [Naming](#-naming) | Files, folders and dates |

## 🔄 Workflow and Planning

<details>
<summary>Show the files</summary>

| File | Kind | When it loads |
|---|---|---|
| 🔄 [ai_sdlc_workflow.md](../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | Always-on rule | Every session |
| 🪜 [ai_sdlc_stages.md](../../../src/claude/rules/on_demand/01_standards/ai_sdlc_stages.md) | On-demand rule | Before work on an SDLC stage |
| 🛡️ [behaviour.md](../../../src/claude/rules/always_on/01_standards/behaviour.md) | Always-on rule | Every session |
| 📤 [claude_saved_plans.md](../../../src/claude/rules/on_demand/02_preferences/claude_saved_plans.md) | On-demand rule | When writing a plan |
| 📐 [claude_plan_file_layouts.md](../../../src/claude/rules/on_demand/02_preferences/claude_plan_file_layouts.md) | On-demand rule | Before saving `spec.md` or `plan.md`, or working out the measures |
| 🗂️ [claude_working_files.md](../../../src/claude/rules/always_on/02_preferences/claude_working_files.md) | Always-on rule | Every session, if installed with `PREFERENCES=1` |
| ✅ [claude_task_reporting.md](../../../src/claude/rules/on_demand/01_standards/conduct/claude_task_reporting.md) | On-demand rule | Before saying a task is done |
| 🧰 [claude_working_habits.md](../../../src/claude/rules/always_on/02_preferences/claude_working_habits.md) | Always-on rule | Every session, if installed with `PREFERENCES=1` |
| 🤖 [claude_loops_and_batches.md](../../../src/claude/rules/on_demand/02_preferences/claude_loops_and_batches.md) | On-demand rule | Before proposing a loop, unattended run or trial of a change |
| 🙈 [claude_blind_reviews.md](../../../src/claude/rules/on_demand/02_preferences/claude_blind_reviews.md) | On-demand rule | Before a blind review or naming several files |
| 📏 [proportionality_test.md](../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) | On-demand rule | Before proposing or approving a new script, tool, hook or pipeline, or when asked if a change is over-engineered |
| ⏱️ [claude_turn_limits.md](../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | On-demand rule | When setting turn caps for `claude -p` or another unattended run |

</details>

## 🔐 Security

<details>
<summary>Show the files</summary>

| File | Kind | When it loads |
|---|---|---|
| 🔐 [security.md](../../../src/claude/rules/always_on/01_standards/security.md) | Always-on rule | Every session |
| 🛡️ [code_security.md](../../../src/claude/rules/path_scoped/01_standards/code_security.md) | Path-scoped rule | Reading `.py`, `.sh`, `.sql`, `.tf` or `.tfvars` files |
| 🔑 [permission_recommendations.md](../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | On-demand rule | Before recommending a permission or allowlist change |

</details>

## 🧠 Claude Config Authoring

<details>
<summary>Show the files</summary>

| File | Kind | When it loads |
|---|---|---|
| 🧭 [guiding_principles.md](../../../src/claude/rules/on_demand/01_standards/claude_config/guiding_principles.md) | On-demand rule | Before proposing a rule, skill, hook, import, setting or memory note |
| 🏷️ [claude_naming_patterns.md](../../../src/claude/rules/on_demand/01_standards/claude_config/claude_naming_patterns.md) | On-demand rule | Before naming a new rule, skill, agent or config folder |
| 🔑 [permission_recommendations.md](../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | On-demand rule | Before recommending a permission or allowlist change |

</details>

## 🧪 Testing

<details>
<summary>Show the files</summary>

| File | Kind | When it loads |
|---|---|---|
| 🧪 [path_scoped/01_standards/testing.md](../../../src/claude/rules/path_scoped/01_standards/testing.md) | Path-scoped rule | Reading `.py`, `.sh` or dbt model `.sql` files |
| 📋 [on_demand/01_standards/testing.md](../../../src/claude/rules/on_demand/01_standards/testing.md) | On-demand rule | Before writing or reviewing a test |

</details>

## 🌿 Git and PRs

<details>
<summary>Show the files</summary>

| File | Kind | When it loads |
|---|---|---|
| 🌿 [git.md](../../../src/claude/rules/on_demand/01_standards/git.md) | On-demand rule | Before any git command, or when the worktree hook blocks an edit |
| 🔍 [claude_pr_review.md](../../../src/claude/rules/always_on/02_preferences/claude_pr_review.md) | Always-on rule | Every session, if installed with `PREFERENCES=1` |
| 🔁 [claude_pr_review_loop.md](../../../src/claude/rules/on_demand/02_preferences/claude_pr_review_loop.md) | On-demand rule | Before running `git-create-pr` |

</details>

## ✏️ Writing and Docs

<details>
<summary>Show the files</summary>

| File | Kind | When it loads |
|---|---|---|
| ✏️ [claude_writing_style.md](../../../src/claude/rules/always_on/02_preferences/claude_writing_style.md) | Always-on rule | Every session, if installed with `PREFERENCES=1` |
| 📝 [claude_output_format.md](../../../src/claude/rules/always_on/02_preferences/claude_output_format.md) | Always-on rule | Every session, if installed with `PREFERENCES=1` |
| 🧱 [claude_markdown_style.md](../../../src/claude/rules/on_demand/02_preferences/claude_markdown_style.md) | On-demand rule | Before writing or restructuring a markdown doc |
| 👥 [audience_and_depth.md](../../../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth.md) | On-demand rule | Before writing for people outside the repo, such as a Confluence page, ticket or email |
| 👥 [audience_and_depth_team_conventions.md](../../../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth_team_conventions.md) | On-demand rule | Before setting a page's depth for this team's audiences |

</details>

## 📛 Naming

<details>
<summary>Show the files</summary>

| File | Kind | When it loads |
|---|---|---|
| 📛 [naming_standards.md](../../../src/claude/rules/always_on/01_standards/naming_standards.md) | Always-on rule | Every session |
| 📅 [datetime.md](../../../src/claude/rules/on_demand/style_guides/utilities/datetime.md) | On-demand rule | When writing a date or time into a name, code or log |
| 📅 [datetime_team_conventions.md](../../../src/claude/rules/on_demand/style_guides/utilities/datetime_team_conventions.md) | On-demand rule | Before writing a date into a filename or human-facing document |

</details>

## 🛠️ Keeping This Page Up to Date

This page lists parent files only, since each parent links its own child files, whose names start with `_`. A test fails when a parent rule is missing, except the style guides. The page sits in `docs/`, so it's never installed with the rules.
