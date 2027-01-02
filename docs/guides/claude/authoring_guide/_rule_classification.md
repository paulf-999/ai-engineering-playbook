# 🧭 Sorting a Rule by Kind

**Purpose:** [how to decide](#️-deciding) whether a rule is a standard, a team convention or a preference, [where each lives](#-where-each-lives) and [how to split a guide](#️-splitting-a-guide-by-kind), for anyone adding or changing one. Part of the [authoring guide](../authoring_guide.md).

## 🗂️ The Three Kinds

| Kind | What it is | Installs |
|---|---|---|
| 🧰 **Standard** | Good practice for anyone using the tool, whatever their team | Always |
| 🏢 **Team convention** | This company's own choice for its shared work | By default, since the repo starts the team from its shared conventions |
| 👤 **Preference** | Something the maintainer has ruled a preference | Only with `make install PREFERENCES=1`, and never in a one-repo install |

Team conventions cover folder layouts, environment names, naming patterns, macros, helper modules, CI and vendor tools, lint skips, required fields, version pins and house writing style.

## ⚖️ Deciding

Ask these in order, and stop at the first yes:

1. 👤 **Is It on the [Preference List](#-preference-list)?** If so, it's a preference. A new one needs the maintainer's ruling.
2. 🏢 **Does It Name This Company's Files, Tools, Teams or Roles?** If so, it's a team convention. Examples are `includes/common.py`, Azure Pipelines, the `data_management` owner or CODEOWNERS steps.
3. 🎨 **Is It a Pick between Equally Valid Styles?** It's a standard only when it matches the guide's [reference](#-style-references), and a team convention otherwise, including where the reference is silent.
4. 🔢 **Is It a Number?** It's a team convention when the reference or the tool's own default sets a different one, such as 120-character lines where ruff defaults to 88. It's a standard when neither sets one, such as a 3-day lookback.
5. 🧰 **Otherwise,** it's a standard.

The maintainer has also ruled on these:

- 🧰 **Standards:** `snake_case` names, and Claude's skill and agent naming patterns, which the Agent Skills spec sets, in `always_on/01_standards/naming_standards.md`.
- 👤 **Preference:** writing style, such as brevity, leading with what something does and British spelling, in `always_on/02_preferences/claude_writing_style.md`.

## 📂 Where Each Lives

Every rule sits in a load-time folder, then a kind folder, numbered so they sort in the order they apply: `rules/<always_on|path_scoped|on_demand>/<01_standards|02_preferences>/`.

- 🧰 **Standards:** in `01_standards/`.
- 🏢 **Team Conventions:** in a `_team_conventions` file beside the standard or style guide they extend.
- 🎨 **Style Guides:** in `path_scoped/style_guides/` and `on_demand/style_guides/`.
- 👤 **Preferences:** in `02_preferences/`, or for a skill, named in the installer's [`is_preference()`](../../../../src/sh/claude_install_config/_file_selection.sh).

## ✂️ Splitting a Guide by Kind

When one guide holds both kinds, split it rather than mixing them:

- 📂 **Sibling File:** put the team conventions of `path_scoped/style_guides/<path>.md` in `path_scoped/style_guides/<path>_team_conventions.md`.
  - **Same Globs:** give both the same `paths:` list, which `test_rules_structure.py` checks, so both load on a matching file.
- 🔗 **Refer by Role:** where a standard depends on a convention, keep the generic rule in the guide and name the convention by role, such as "the team's row-limiting macro", linking to the team file.
- 🧩 **Children:** put bulky detail in `on_demand/style_guides/<path>/_<aspect>_team_conventions.md`, beside the guide's own children.
  - **Size:** children on either side of a split may be under the [authoring guide](../authoring_guide.md#-every-file)'s usual floor.
- 🚫 **No Restating:** a convention lives in one team file only.
- 🍴 **Forks:** another team keeps the standards and replaces every `_team_conventions` file, plus `on_demand/style_guides/sql/snowflake.md`.

## 👤 Preference List

- 💬 **Replies and Writing:** the reply format, bold-keyword bullets, the writing style rule and the markdown style rule.
- 🔍 **Review:** how much review a plan or new PR gets, and blind reviews.
- 🧰 **Working Habits:** such as deleting merged branches without asking, loops and batches, and moving into a worktree before editing.
- 🗂️ **Saved Files:** where Claude saves plans, TODOs, drafts, error write-ups and session notes.
- 🔁 **Setup Tuning:** how someone tunes their own setup, with the `claude-kaizen` and `claude-capture-session-prompts` skills.
- 🎯 **Daily Planning:** logging ideas and time boxes, and a daily brief, with the `claude-daily-focus` skill.

## 📖 Style References

| Guide | Reference |
|---|---|
| dbt and SQL | dbt Labs' style guide |
| Python | PEP 8 and ruff's defaults |
| Bash | Google's shell style guide |
| Ansible | ansible-lint's defaults |
| Terraform | HashiCorp's style guide |
| Docker | Docker's best practices |
| Makefile | the GNU Make manual |
| Airflow | the Airflow docs |
| GitHub Actions | GitHub's security hardening guide for Actions |
| Azure DevOps | Microsoft's "Secure Azure Pipelines" guidance |
| Datetime | ISO 8601 |
| Mermaid, Jira, naming and audiences | none, so every style pick is a team convention |
