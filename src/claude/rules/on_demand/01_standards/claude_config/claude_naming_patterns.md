# 🏷️ Claude Naming Patterns

**Purpose:** the name each kind of Claude config artefact takes, with an example of each.

| Artefact | Pattern | Example |
|---|---|---|
| 📝 **Rule** | `<concept>.md`, named for the concept it covers | `naming_standards.md` |
| 🛠️ **Skill** | `<domain>-<action>`, a domain then an imperative verb, or `<domain>-<topic>` if no one verb covers its actions, per the [Agent Skills spec](https://agentskills.io/specification) | `confluence-create-page`, `claude-daily-focus` |
| 🤖 **Agent** | `agents/<group>/<domain>-<purpose>/AGENT.md`, hyphenated to match skills | `agents/core/technical-writer/AGENT.md` |

- 🌐 **Skill Domains:** start a skill's name with `claude`, `git`, `jira` or `confluence`, and ask the user before adding another.
- 🗂️ **Group Related Rules:** put rules for one domain in a subfolder, such as `style_guides/sql.md`.
- 📁 **Working Folders:** start a folder you or a component adds to the Claude config directory with `_`, such as `_templates/`, and leave the ones Claude Code makes, such as `memory/`, as they are.
- 💾 **Skill Data:** keep what a skill saves between runs in `_skill_data/<skill>/`, in snake_case, such as `_skill_data/claude_daily_focus/`.
- 🔽 **Child Files:** start a file with `_` when only its parent rule links to it, as in `terraform/_terraform_naming.md`, and make the rest of the name read alone, without its folder.
- 💤 **On-Demand Files:** name them the same way, and put them in the repo's `rules/on_demand/`, which installs to `_rules_on_demand/`.

## 📞 Called By

This rule is invoked by [`rules/always_on/01_standards/naming_standards.md`](../../../always_on/01_standards/naming_standards.md), before naming a new rule, skill, agent or config folder.
