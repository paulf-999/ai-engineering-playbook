# 📚 Docs Folder Guide

**Purpose:** what each folder under `docs/` holds, and where a new doc goes.

The folders, starting with the one most readers want:

- 🏗️ **Design:** [`target_architecture/`](target_architecture/) explains how the Claude Code instructions are set up and why, with the research behind them. Start here.
- 👀 **Examples:** [`examples/`](examples/) shows what Claude does differently with the playbook installed, such as [a dbt model](examples/dbt/dbt_before_and_after.md).
- 📜 **Decisions:** [`adr/`](adr/) holds architecture decision records, short pages on why a lasting rule exists, such as [the PR size cap](adr/log/0001_pr_size_cap.md).
- 📝 **Change Plans:** [`claude_change_plans/`](claude_change_plans/) holds the intent, spec and plan agreed for each planned change, by month.
- 👥 **Guides:** [`guides/`](guides/) holds how-to guides for contributors, such as the [Git branching strategy](guides/git_branching_strategy.md) and the [authoring guide](guides/authoring_guide.md).
- 🗂️ **Templates:** [`templates/`](templates/) holds master docs to clone per project, such as the [TOGAF project template](templates/togaf_project_template.md).
- 🛠️ **How the Repo Maintains Itself:** the top-level [`maintenance/`](../maintenance/) folder, kept apart from these docs, covers upkeep, such as the token report and the scores given to tests, rules and the repo.

## 🆕 Adding a Doc

1. Put it in the folder for its reader, from the list above.
2. Open it as [`audience_and_depth.md`](../src/claude/rules/on_demand/01_standards/conduct/audience_and_depth.md#-openings) sets out.
