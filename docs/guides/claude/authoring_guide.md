# 🛠️ Authoring Guide

**Purpose:** how to build a new rule, skill or agent for `src/claude/`, for anyone adding one. Once the installed [guiding principles](../../../src/claude/rules/on_demand/01_standards/claude_config/guiding_principles.md) say it's worth adding, open its page, then follow Every File, plus Portable Paths for scripts.

| Page | What it covers |
|---|---|
| 📝 [Rules](authoring_guide/_authoring_rules.md) | Picking when it loads, wiring up pointers, and checking it before merging |
| 🧭 [Rule Kinds](authoring_guide/_rule_classification.md) | Whether it's a standard, a team convention or a preference, and where it lives |
| 🛠️ [Skills](authoring_guide/_authoring_skills.md) | The folder layout, scope, triggers and checks |
| 🤖 [Agents](authoring_guide/_authoring_agents.md) | When to build one, and how to write and check it |

## ✅ Every File

- 🔁 **No Duplicate:** search the rules, skills and agents for one already covering the need, and extend it instead.
- 📋 **Start from a Template:** copy the matching file from [`src/claude/_templates/`](../../../src/claude/_templates/README.md).
- 🎯 **Opening:** an H1 with an emoji, then the Purpose line [`audience_and_depth.md`](../../../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth.md#-openings) sets out.
- 🔑 **Bullets:** open each with a bold keyword and keep it to one sentence.
- 1️⃣ **One Concept:** keep each file to one, splitting anything broader as below.

### ✂️ Splitting a File

Split a file into a parent and 2 or more `<parent>/_<aspect>.md` children:

- 📏 **When:** only once it would pass the [Rule size cap](../../target_architecture/architecture/_budget_and_guards.md#️-design-guards).
- 🧩 **Rule Children:** at least the 40 lines [`test_rules_structure.py`](../../../tests/src/claude/test_rules_structure.py) checks, since a smaller one saves too little context to be worth its own file and pointer.
- 🚪 **Can Be Shorter:** children of an always-on rule, split to keep every session cheap, and docs pages such as this guide's, which aren't rules.

## 🌍 Portable Paths

Hooks, scripts and tests for the config must work on any machine:

- 🚫 **No Hard-Coded Paths:** never hard-code a home folder, username or `~/.claude` path, since the config directory varies between machines.
- 🐍 **Python:** read the config directory from `CLAUDE_CONFIG_DIR`, using `~/.claude` only as the fallback when it's unset.
- 🐚 **Shell:** resolve paths from the script's own location, using `"$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"`.
- 🛡️ **Guard Clauses Too:** compare against the resolved directory, never a substring such as `*".claude/"*`.
- 📅 **Why:** hard-coded paths pass on the machine that wrote them and fail silently elsewhere.
