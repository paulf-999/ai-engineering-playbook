# ADR 0009: Claude Change Plans Are Grouped by Month

- **Status:** superseded by 0010
- **Date:** 2026-12-28
- **Risk Level:** high-risk

## 🧩 Problem

[ADR 0008](0008_shared_change_plans.md) commits each change's plan to one flat folder, `docs/change_plans/`. That list grows with every planned change, and the name doesn't say the plans are Claude's.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Rename the folder, and group plans by year and month | The name says whose plans they are, and each list stays short | Links to the old paths on `main` break, and a repo using the old name must rename it |
| ❌ Group by month, and keep the name | No repo has to rename its folder | The name still doesn't say whose plans they are |
| ❌ Keep one flat folder | Nothing to move | The list keeps growing |

## ✅ Decision

- 📁 **Files:** `git-create-pr` commits `1_intent.md`, `2_spec.md` and `3_plan.md`, numbered in reading order, to `docs/claude_change_plans/YYYY/MM/<change>/`, when the change has a saved plan.
- 📅 **Month:** the year and month come from the date that starts the change's folder name, which keeps that date.
- 🔗 **In the PR:** one bullet links the files, as ADR 0008 decided.
- 🔀 **Opt-In:** it happens only in a repo that has a `docs/claude_change_plans/` folder, and the old name isn't recognised.
- 📏 **Size Limits:** those three files don't count towards the limits in [ADR 0007](0007_pr_size_cap_open_label.md).

## ⚖️ Consequences

- ➕ **Easier:** readers open one month at a time, and can tell the plans are Claude's.
- ➖ **Harder:** a repo that still has `docs/change_plans/` shares no plans until it renames the folder.
- 🔁 **To Change It:** delete `docs/claude_change_plans/` to stop sharing in one repo, or supersede this ADR to stop everywhere.
