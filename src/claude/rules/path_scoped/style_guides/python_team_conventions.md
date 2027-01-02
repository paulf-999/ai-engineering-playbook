---
paths:
  - "**/*.py"
---
# 🐍 Python Team Conventions

**Purpose:** this team's own Python choices. Another team can replace them with its own, while the standards stay in `python.md`.

🧭 **Existing Projects First:** where a project already has its own clear layout, names, style or tools, follow those instead of this file and the team conventions it points to, and say so once. Use these conventions in a new or empty project, or where there's no clear pattern.

- 🏷️ **Single Letters:** no single-letter names outside loop counters.
- 📝 **Docstring Fields:** reST, such as `:param:`.
- 💬 **Comments:** above the code they describe, never at the end of a line.
- 📏 **Limits:** 4 or fewer parameters (`max-args = 4`), 3 or fewer nesting levels (`max-nested-blocks = 3`), functions aimed at 30 lines and split past 40, and 120-character lines. These tighten ruff's defaults of 5, 5 and 50 statements, and loosen its 88.
- 🏷️ **Module Metadata:** only `__author__` and `__version__`.
- 🔽 **Function Order:** the entry point first, then the functions it calls.
- 🔧 **Test Helpers:** `_make_*()` helpers in place of custom fixtures.
- 📁 **Test Grouping:** `# --- <topic> tests ---` comments.

## 📚 Read on Demand

- [`_rules_on_demand/style_guides/python/_environment_team_conventions.md`](../../on_demand/style_guides/python/_environment_team_conventions.md), in your Claude config directory, when setting up a virtual environment or dependencies.
- [`_rules_on_demand/style_guides/python/_testing_team_conventions.md`](../../on_demand/style_guides/python/_testing_team_conventions.md), before writing test setup helpers or grouping tests.
