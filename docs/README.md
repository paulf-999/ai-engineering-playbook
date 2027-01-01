# 📚 Docs Folder Guide

**Purpose:** what each folder under `docs/` holds, and where a new doc goes.

Start with the first folder, the one most readers want:

| Folder | What It Holds | Example |
|---|---|---|
| 🏗️ [`target_architecture/`](target_architecture/) | How the Claude Code setup works, and why | [Design principles](target_architecture/design_principles.md) |
| 📜 [`decisions/`](decisions/) | [Decision records](decisions/adr/README.md) and [change plans](decisions/claude_change_plans/README.md) | [The PR size cap](decisions/adr/log/0001_pr_size_cap.md) |
| 👥 [`guides/`](guides/) | How-to guides for contributors, and for data platform tasks | [Git branching strategy](guides/git_branching_strategy.md) |
| 💡 [`ai_backlog/`](ai_backlog/) | AI ideas worth trying, in priority order | [Snowflake ideas](ai_backlog/ai_recommendations_snowflake.md) |
| 🗄️ [`other/`](other/) | Background most readers can skip | [Measured runs](other/rules_evidence/rules_measured.md) |

The top-level [`maintenance/`](../maintenance/) folder covers the repo's own upkeep.

## 🆕 Adding a Doc

1. Put it in the folder for its reader, from the table above.
2. Open it as [`audience_and_depth.md`](../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth.md#-openings) sets out.
