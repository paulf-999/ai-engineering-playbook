# 📚 Docs Folder Guide

**Purpose:** what each folder under `docs/` holds, and where a new doc goes.

Start with the first folder, the one most readers want:

| Folder | What It Holds | Example |
|---|---|---|
| 🏗️ [`target_architecture/`](target_architecture/) | How the Claude Code instructions are set up and why, with the research behind them | [Design principles](target_architecture/design_principles.md) |
| 📜 [`adr/`](adr/) | Architecture decision records, short pages on why a lasting rule exists | [The PR size cap](adr/log/0001_pr_size_cap.md) |
| 📝 [`claude_change_plans/`](claude_change_plans/) | The intent, spec and plan agreed for each planned change, by month | [Grouping saved plans by month](claude_change_plans/2026/12/2026_12_28_group_saved_plans_by_month/1_intent.md) |
| 👥 [`guides/`](guides/) | How-to guides for contributors | [Git branching strategy](guides/git_branching_strategy.md) |
| 🗄️ [`other/`](other/) | Background most readers won't need, such as test runs of Claude with and without the rules | [Measured runs](other/rules_evidence/rules_measured.md) |

The top-level [`maintenance/`](../maintenance/) folder, kept apart from these docs, covers the repo's upkeep, such as the token report and the scores given to tests, rules and the repo.

## 🆕 Adding a Doc

1. Put it in the folder for its reader, from the table above.
2. Open it as [`audience_and_depth.md`](../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth.md#-openings) sets out.
