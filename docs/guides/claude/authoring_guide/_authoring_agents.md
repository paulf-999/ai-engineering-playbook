# 🤖 Authoring Agents

**Purpose:** when to build an agent, a helper Claude hands work to, and how to write and check it, for anyone adding one. Part of the [authoring guide](../authoring_guide.md).

## 👥 When to Build One

Only when the work needs a separate context or independent view, such as a blind review. Otherwise, use a skill for procedures or a rule for guidance.

## ✍️ Write It

- 📄 **Template:** start from `_templates/AGENT.md.template`, keeping to about 40 to 60 lines.
- 🏷️ **Name and Place:** follow [`claude_naming_patterns.md`](../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_naming_patterns.md).
- 🗣️ **Description:** say when to delegate to it, as Claude Code decides from this alone, and keep it short, as it's always loaded.
- 🔐 **Tools:** list only what the job needs, since omitting `tools:` grants every tool.
  - **Isolation:** set `isolation: worktree` only for an agent that changes files.
- 🚧 **Constraints:** say what it doesn't do, and why.

## 🏁 Before Merging

Run the [same checks as for a skill](_authoring_skills.md#-before-merging). For its evals:

- 🧪 **Scenario:** a self-contained `run:` prompt, optionally with `must_match` patterns.
- 🏷️ **Tag:** `behaviour: true`, so `make evals BEHAVIOUR=1` sends it straight to the agent and grades its assertions.
