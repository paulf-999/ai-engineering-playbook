# 🛡️ Protected Files

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** the files, checks and processes this repo keeps on purpose, so reviews and trims leave them alone even when a reviewer proposes cutting them.

- 🚫 **Declined, Not Acted On:** when a review proposes cutting an item here, record the finding as declined and link this page.
- 💤 **Unused Isn't a Reason to Cut:** a `src/claude/` component that transcripts show going unused stays, since the repo holds the intended setup, not one project's usage.
- 🔀 **Changing the List:** add or remove an item by PR.

## 🔒 Never Trimmed

Their content stays as it is, so bloat and always-on trims come from other files.

| File | Why it's protected |
|---|---|
| [`README.md`](../README.md) | It's the entry page for cold, non-technical readers, so a rewrite keeps its size |
| [`CLAUDE.md`](../CLAUDE.md) and [`src/claude/CLAUDE.md`](../src/claude/CLAUDE.md) | Always-on trims come from `rules/always_on/` instead |
| [`ai_sdlc_workflow.md`](../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | It's the team's workflow for a change, from Intent to Review |
| [`01_principles.md`](../docs/target_architecture/design_principles/01_principles.md) | Sets the principles the rest of the repo is built on |
| [`_budget_and_guards.md`](../docs/target_architecture/architecture/_budget_and_guards.md) | Describes the always-on budget and the guards that enforce it |
| Each skill's `skill.contract.yaml` and [its template](../src/claude/_templates/skills/skill.contract.yaml.template), with every field | Sets the skill's scope, written before its `SKILL.md`, and its fields are kept for future use |
| The two built change plans, [`2026_12_28_slim_test/`](../docs/decisions/claude_change_plans/2026/12/2026_12_28_slim_test/) and [`2026_12_28_tidy_docs_folder/`](../docs/decisions/claude_change_plans/2026/12/2026_12_28_tidy_docs_folder/) | [ADR 0012](../docs/decisions/adr/log/0012_selective_change_plans.md) keeps committed plans as dated records |

## 🧰 Never Removed

These can be slimmed, but not removed or made opt-in.

### ✅ Checks and Reviews

| Item | Why it's protected |
|---|---|
| The 2 git checks: [branch name](../src/sh/git/git_validate_branch_name.sh) and [PR size](../src/sh/git/git_validate_num_file_changes.sh) | The team already knows this git process |
| [`hook_enforcement_plan_sections.sh`](../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Stays on for every engineer |
| [`context_cost.md`](context_cost.md), with its script, test, pre-commit check and `make context_cost` | The per-file token table stays current |
| The [repo audit](quality/quality_audit.md), the [quality rubrics](quality/quality_rubrics.md) and the persona review | How the repo checks itself |
| The README evals in [`claude_run_readme_evals.py`](../src/py/claude_run_readme_evals.py), with its test and `make evals README=1` | They score the README with cold new and experienced readers, beside the persona review |
| The `ALWAYS_ON_TOKEN_BUDGET` and `MAX_FILES_ALLOWED` overrides | The tests use them |
| The model grader in [`claude_run_behaviour_evals.py`](../src/py/claude_run_behaviour_evals.py) | Most behaviour assertions judge meaning, and `must_match` already covers literal patterns |

### 📁 Files and Folders

| Item | Why it's protected |
|---|---|
| [`CONTRIBUTING.md`](../.github/CONTRIBUTING.md) | Stays short, so new detail goes in [`docs/guides/`](../docs/guides/) with a one-line pointer |
| [`docs/decisions/adr/`](../docs/decisions/adr/) | ADRs record rejected options and which decisions still apply, which change plans don't |
| [`CODEOWNERS`](../.github/CODEOWNERS) | Kept for using this repo at work, though today it has one owner |
| [`src/claude/_templates/`](../src/claude/_templates/) | The skill and agent templates are kept for porting |
| [`src/sh/shell_utils.sh`](../src/sh/shell_utils.sh) and its copies in [`_templates/utils/`](../src/claude/_templates/utils/) | Separate copies by choice |
| [`docs/target_architecture/architecture/`](../docs/target_architecture/architecture/) | The child pages split the design for the maintainer's reading |
| [`style_guides/`](../src/claude/rules/on_demand/style_guides/) | A heavy guide is slimmed rather than deleted |
| The further-reading list in [`reference_material/README.md`](../docs/target_architecture/reference_material/README.md) | Kept as a reading list |
| The `*_team_conventions.md` files beside their guides in [`rules/`](../src/claude/rules/) | The split is the team's chosen layout |
| [`agents/core/`](../src/claude/agents/core/) | Follows the `agents/<group>/` naming pattern |
| The `01_standards/` and `02_preferences/` kind folders in `always_on/` and `on_demand/`, and `01_standards/` in `path_scoped/` | `test_rules_structure.py` checks every rule sits in one |
| [`style_guides/jira/`](../src/claude/rules/on_demand/style_guides/jira/) | Follows the guide-plus-children layout of the other style guides |
