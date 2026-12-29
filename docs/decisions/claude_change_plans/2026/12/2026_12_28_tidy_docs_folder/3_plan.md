# Plan: Tidy the `docs/` Folder: Evidence, Decisions, Index and Template

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/decisions_folder

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** `docs/` has clearer folders, a table as its index, and no unreviewed template.
- **Decisions Agreed:**
  - Rename `docs/examples/` to `docs/other/rules_evidence/`, somewhat out of the way, keeping the dbt before-and-after page.
  - Merge its 8 measured pages into [`rules_measured.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/other/rules_evidence/rules_measured.md), giving the shared method once.
  - Move `adr/` and `claude_change_plans/` into `docs/decisions/`, recorded in a new [ADR 0010](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0010_decisions_folder.md).
  - Make `git-create-pr` look for change plans only at the new path.
  - Make the [`docs/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/README.md) list a table, and delete `togaf_project_template.md` from `main`.
- **Assumptions:**
  - Three PRs, each branched from `main` after the one before merges.
  - PRs 2 and 3 need the `oversized-pr` label, as each must land together.
  - Both evidence pages sit directly in `rules_evidence/`, with no topic subfolders.
  - In old ADRs and change plans, only links are fixed, plus [ADR 0009](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0009_claude_change_plans.md)'s Status.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | PR 1: build the table and delete the template. | `docs/templates/` is gone; others have rows. | ✅ Done |
| 2 | PR 2: merge the pages and fix links. | Figures match, and no `docs/examples` link is left. | ✅ Done |
| 3 | PR 3: update the two path tests first, then move the folders. | They fail, then pass. | ✅ Done |
| 4 | PR 3: update the other paths and add [ADR 0010](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0010_decisions_folder.md). | Old paths remain only in dated records. | ✅ Done |
| 5 | Ship each PR, pausing after it. | `make test`, `pre-commit run --all-files` and CI pass. | 🔄 In progress |
