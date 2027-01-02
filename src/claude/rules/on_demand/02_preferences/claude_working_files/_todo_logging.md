# 📝 TODO Logging

**Purpose:** what to do when the user says "add to TODOs", finishes one, or similar.

This is a bespoke list of the user's own tasks. Claude Code's built-in [todo tracking](https://code.claude.com/docs/en/agent-sdk/todo-tracking) is separate, and follows Claude's own steps as it works.

- 📂 **Where:** add a row to the pending items table in `_skill_data/claude_daily_focus/TODO.md` in your Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset), unless the user names another place, and ask before creating the file if it doesn't exist.
- 🔢 **Number:** give it the next number after the highest anywhere in that file, including completed items.
- 🧱 **Columns:** match the existing table's columns and their emoji values, such as `🟢 Low`, `🟡 Medium` or `🔴 High` for the effort.
- 📝 **Description:** bullet the context and what "done" means, joining bullets with `<br>` inside the cell.
- 🎯 **Top 3:** if the file has this list, change it only when the user picks or finishes an item, writing each as `1. #12 Item name (since YYYY-MM-DD)`, with the date it joined the list.
- ✅ **Done:** when the user finishes an item, move its row to the completed items table, keep its number, match that table's columns and strike through each cell (`~~text~~`).

## 📚 Read on Demand

[`_templates/preferences/TODO.md.template`](../../../../_templates/preferences/TODO.md.template), in your Claude config directory, when creating a missing `TODO.md`, for its table layout.

## 📞 Called By

This rule is invoked by [`rules/always_on/02_preferences/claude_working_files.md`](../../../always_on/02_preferences/claude_working_files.md), when the user asks to add or complete a TODO.
