# 🧭 Sorting a Rule by Kind

**Purpose:** how to decide whether a rule is a standard, a team convention or a preference, and where each kind lives, as part of the [authoring guide](../authoring_guide.md).

## 🗂️ The Three Kinds

Every rule sits in a load-time folder, then a kind folder: `rules/<always_on|path_scoped|on_demand>/<01_standards|02_preferences>/`, numbered so they sort in the order they apply. A team convention sits beside the standard it extends, with the kind shown by a `_team_conventions` file name, as "Splitting a guide by kind" below sets out. Style guides live in `path_scoped/style_guides/` and `on_demand/style_guides/`.

| Kind | Test | Folder | Installs |
|---|---|---|---|
| 🧰 **Standard** | Good practice for anyone using the tool, whatever their team | `01_standards/` | Always |
| 🏢 **Team convention** | This company's own choice for its shared work: folder layouts, environment names, naming patterns, macros, helper modules, CI and vendor tools, lint skips, required fields, version pins or house writing style | A `_team_conventions` file beside the standard or style guide it extends | By default, since the repo starts the team from its shared conventions |
| 👤 **Preference** | Something the maintainer has ruled a preference: how Claude lays out its replies and docs, where it keeps one user's own working files, how much review a plan or new PR gets, or how someone tunes their own setup | `02_preferences/`, or named in the installer's [`is_preference()`](../../../../src/sh/claude_install_config/_file_selection.sh) for a skill | Only with `make install PREFERENCES=1`, and never in a one-repo install |

## ⚖️ Deciding

Ask these in order, and stop at the first yes:

1. 👤 **Is It on the Preference List?** The reply format, bold-keyword bullets, the writing style rule, the markdown style rule, how much review a plan or new PR gets, working habits such as deleting merged branches without asking, blind reviews, loops and batches, moving into a worktree before editing, the `claude-kaizen` and `claude-capture-session-prompts` skills, and where Claude saves plans, TODOs, drafts, error write-ups and session notes are preferences. A new preference needs the maintainer's ruling.
2. 🏢 **Does It Name This Company's Files, Tools, Teams or Roles?** Examples are `includes/common.py`, Azure Pipelines, the `data_management` owner or CODEOWNERS steps. If so, it's a team convention.
3. 🎨 **Is It a Pick between Equally Valid Styles?** It's a standard only when it matches the guide's reference below, and a team convention otherwise, including where the reference is silent.
4. 🔢 **Is It a Number?** It's a team convention when the reference or the tool's own default sets a different one, such as 120-character lines where ruff defaults to 88. It's a standard when neither sets one, such as a 3-day lookback.
5. 🧰 **Otherwise,** it's a standard.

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

**Maintainer's Rulings:** `snake_case` names, and Claude's skill and agent naming patterns, which the Agent Skills spec sets, are standards, in `always_on/01_standards/naming_standards.md`. Writing style, such as brevity, leading with what something does and British spelling, is a preference, in `always_on/02_preferences/claude_writing_style.md`.

## ✂️ Splitting a Guide by Kind

When one guide holds both kinds, split it rather than mixing them:

- 📂 **Sibling File:** a guide at `path_scoped/style_guides/<path>.md` gets its team conventions beside it, at `path_scoped/style_guides/<path>_team_conventions.md`, with the same `paths:` list, so both load on a matching file. `test_rules_structure.py` checks the globs match.
- 🔗 **Refer by Role:** where a standard depends on a convention, the guide keeps the generic rule and names the convention by role, such as "the team's row-limiting macro", linking to the team file.
- 🧩 **Children:** bulky detail goes in `on_demand/style_guides/<path>/_<aspect>_team_conventions.md` children, in the same folder as the guide's own `<path>/` children. Children on either side of a split may be under the [authoring guide](../authoring_guide.md#-every-file)'s usual floor.
- 🚫 **No Restating:** a convention lives in one team file only.
- 🍴 **Forks:** another team swaps in its own conventions by replacing the `*_team_conventions*` files under `style_guides/` and `on_demand/style_guides/sql/snowflake.md`, plus the other `_team_conventions` files, and keeps the standards.
