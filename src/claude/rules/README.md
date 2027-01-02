# 📏 Rules

**Purpose:** where this repo keeps the rules Claude follows, for anyone finding, adding or changing one. Use it to pick a folder by when a rule loads.

## ⚙️ How a Rule Loads

[Claude Code](https://code.claude.com/docs/en/memory) loads a rule in one of three ways:

| Folder | When it loads |
|---|---|
| 🔁 [`always_on/`](always_on/) | Each session, as it has no `paths:` list, so it always costs context |
| 📂 [`path_scoped/`](path_scoped/) | Only when Claude reads or edits a file matching its frontmatter's `paths:` list |
| 💤 [`on_demand/`](on_demand/) | Only when a rule's "Read on Demand" link or a hook sends Claude there, so it installs as `_rules_on_demand/`, outside `rules/` |

## 🧪 Evals

[`evals.yaml`](evals.yaml) checks each rule earns its place: `make evals RULES=1` runs every prompt with and without its rule, and reports whether the rule helps.
