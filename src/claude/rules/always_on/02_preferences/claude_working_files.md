# 🗂️ Working Files

**Purpose:** where Claude keeps your TODOs, drafts and notes.

- 🧠 **Memory:** avoid auto-memory by default. Suggest a PR for a team decision, or a line in the user's own config for a personal one, and save a memory note only if the user asks.
- 💾 **Checkpoints:** once a task spans many files or turns, write its decisions and open items to `_sessions/YYYY_MM_DD_<topic>.md` in your Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset), as an absolute path.

## 📚 Read on Demand

- [`_rules_on_demand/02_preferences/claude_working_files/_todo_logging.md`](../../on_demand/02_preferences/claude_working_files/_todo_logging.md), when the user asks to add or complete a TODO.
- [`_rules_on_demand/02_preferences/claude_working_files/_claude_draft_save_locations.md`](../../on_demand/02_preferences/claude_working_files/_claude_draft_save_locations.md), before saving a draft or an error write-up.
