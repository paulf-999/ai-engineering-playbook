# 🎨 Mermaid Team Conventions: Styling

**Purpose:** this team's node shapes, node content format and styling classes.

## 📋 Contents

- [🟦 Node shapes](#-node-shapes)
- [📝 Node content format](#-node-content-format)
- [🎨 Styling](#-styling)

---

## 🟦 Node Shapes

| Shape | Syntax | Use for |
|---|---|---|
| Rectangle | `["..."]` | Standard action step |
| Diamond | `{"..."}` | Decision / branch |
| Hexagon | `{{text}}` | Milestone — key state reached |
| Stadium (pill) | `([text])` | Terminal — Start, Stop, Return |

---

## 📝 Node Content Format

Action steps use a two-line structure:

```text
["<b>N: Step name</b>

<i>detail line</i>"]
```

- **Bold Title** — step number + name: `<b>1: Identify PR</b>`
  - Step numbers apply to **main-flow action steps only** — branch/conditional nodes, terminals, and decision nodes are not numbered
  - Branch/conditional rectangle nodes (off the main numbered sequence) use the same two-line format but omit the step number: `<b>Truncation warning</b>`
- **Blank Line** — required between title and detail; affects rendering in some Mermaid versions
- **Italic Detail** — optional, one line: `<i>description or cmd: command</i>`
  - Use **`cmd:` prefix** only when naming an actual CLI command (e.g. `cmd: gh api POST`)
  - Omit `cmd:` for prose descriptions

---

## 🎨 Styling

- Define `classDef milestone` on **every** diagram
- Add `classDef failure` **only** when failure terminal nodes are present — do not define it if unused

```text
classDef milestone fill:#2e7d32,stroke:#1b5e20,color:#fff,font-size:18px
classDef failure fill:#c62828,stroke:#b71c1c,color:#fff

%% apply to milestone hexagon nodes
class M milestone
%% include only when failure terminals exist
class FAIL failure
```

## 📞 Called By

This rule is invoked by [`rules/path_scoped/style_guides/utilities/mermaid_team_conventions.md`](../../../path_scoped/style_guides/utilities/mermaid_team_conventions.md), when choosing node shapes, node text or styling.
