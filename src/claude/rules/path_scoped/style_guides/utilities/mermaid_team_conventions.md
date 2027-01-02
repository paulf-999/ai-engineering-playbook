---
paths:
  - "**/*.mmd"
---
# 🔀 Mermaid Team Conventions

**Purpose:** this team's own diagram choices. Another team can replace them with its own, while the standards stay in `mermaid.md`.

🧭 **Existing Projects First:** where a project already has its own clear layout, names, style or tools, follow those instead of this file and the team conventions it points to, and say so once. Use these conventions in a new or empty project, or where there's no clear pattern.

## 🧭 Direction

Always use top-down layout:

```text
flowchart TD
```

## 📍 Placement

| Context | Location | How to reference |
|---|---|---|
| Skills | `flow.md` child page, co-located with `SKILL.md` | `See [\`flow.md\`](flow.md) for the full decision flow.` |
| Role READMEs | Inline under `## Install sequence` or equivalent heading | — |

- Do not embed diagrams directly in `SKILL.md` — a child page keeps `SKILL.md` short.

## 📚 Read on Demand

[`_rules_on_demand/style_guides/utilities/mermaid_styling_team_conventions.md`](../../../on_demand/style_guides/utilities/mermaid_styling_team_conventions.md), in your Claude config directory, when choosing node shapes, node text or styling.
