# 📚 Docs Folder Guide

**Purpose:** what each folder under `docs/` holds, and where a new doc goes.

Start with the first folder, the one most readers want:

| Folder | What It Holds | Example |
|---|---|---|
| 🏗️ [`target_architecture/`](target_architecture/) | How the Claude Code instructions are set up and why, with the research behind them | [Design principles](target_architecture/design_principles.md) |
| 📜 [`decisions/`](decisions/) | What was decided and why: [architecture decision records](decisions/adr/README.md) for lasting rules, and [change plans](decisions/claude_change_plans/README.md) for changes agreed before they were built | [The PR size cap](decisions/adr/log/0001_pr_size_cap.md) |
| 👥 [`guides/`](guides/) | How-to guides for contributors | [Git branching strategy](guides/git_branching_strategy.md) |
| 🗄️ [`other/`](other/) | Background most readers won't need, such as test runs of Claude with and without the rules | [Measured runs](other/rules_evidence/rules_measured.md) |

The top-level [`maintenance/`](../maintenance/) folder, kept apart from these docs, covers the repo's upkeep, such as the token report and the scores given to tests, rules and the repo.

## 🆕 Adding a Doc

1. Put it in the folder for its reader, from the table above.
2. Open it as [`audience_and_depth.md`](../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth.md#-openings) sets out.
