# 📝 Claude Change Plans

**Purpose:** the plans a team agreed before building, for anyone reviewing or building from one: [what's in a plan](#-whats-in-a-plan), [how it's built](#-from-plan-to-build) and [how to turn this on](#️-turning-it-on).

Most changes add nothing here, as one that ships in one PR has its reasons in its ticket, issue or PR. In this repo:

- 📝 **Committed Here:** only a plan that needs line-by-line review.
- 🐙 **In a [GitHub Issue](../../../src/claude/rules/on_demand/01_standards/claude_plan_github_issues.md):** other plans of 15 lines or more, or that a later Claude session will build from.

## 📂 What's in a Plan

Each change has a folder, grouped by month, `YYYY/MM/<change>/`, using the date that starts its name, such as `2026/12/2026_12_28_slim_test/`:

| File | Answers |
|---|---|
| 🎯 `1_intent.md` | Why are we doing this, and how will we know it worked? |
| 📐 `2_spec.md` | What changes, and what's left out? |
| 🗺️ `3_plan.md` | Which steps were agreed, and what proves each one? |

**Reviewing a PR?** Read the files in number order, and check a build's diff against `2_spec.md`.

## 🤝 From Plan to Build

1. **Agree:** Claude agrees the plan with the author before building.
2. **Commit:** [`git-create-pr`](../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) commits a cleaned copy, linked from the PR. That's a separate plan PR, merged before any code is written.
3. **Build:** the plan PR's author builds it, unless that PR names someone else. Ask Claude to build from the plan's folder. It works from the version on `main`, and stops if the plan no longer fits.
4. **Leave It:** once its change is built and merged, don't update the plan, since it shows what was agreed at the time.

The status line in `3_plan.md` tracks it:

| Status | Meaning | Set by |
|---|---|---|
| `⏳ Approved, not built` | The approach is agreed once this merges, and the build hasn't merged | The plan PR |
| `✅ Built` | The change has merged | The build PR |

## ⚙️ Turning It On

- 🔀 **Opting In:** this folder turns the behaviour on, so a repo without `docs/decisions/claude_change_plans/` commits no plans.
- 🌐 **Docs Sites:** if a tool publishes your `docs/` folder as a public site, exclude this folder.

## 📜 Why

[ADR 0012](../adr/log/0012_selective_change_plans.md) records when a plan is committed and why, [ADR 0013](../adr/log/0013_plan_issues.md) why this repo's other plans go in issues, and [ADR 0010](../adr/log/0010_decisions_folder.md) why they sit here. The two plans from 2026-12-28 were committed with their change, not before it.
