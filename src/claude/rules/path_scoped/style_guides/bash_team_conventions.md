---
paths:
  - "**/*.sh"
---
# 🖥️ Bash Team Conventions

**Purpose:** this team's own shell choices. Another team can replace them with its own, while the standards stay in `bash.md`.

🧭 **Existing Projects First:** where a project already has its own clear layout, names, style or tools, follow those instead of this file and the team conventions it points to, and say so once. Use these conventions in a new or empty project, or where there's no clear pattern.

- 🔠 **Variables:** `UPPER_SNAKE_CASE` for every variable.
- 🧰 **Helpers:** the team's script template and `shell_utils.sh` helpers, below.

## 📚 Read on Demand

- [`_templates/utils/template_bash_script.sh`](../../../_templates/utils/template_bash_script.sh), in your Claude config directory, when the repo has no script template of its own.
- [`_templates/utils/shell_utils.sh`](../../../_templates/utils/shell_utils.sh), in your Claude config directory, for its functions and which log level suits each message, when the repo has a shared `shell_utils.sh`.
