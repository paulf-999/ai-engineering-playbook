# 📝 Claude Change Plans

**Purpose:** the plans a team agreed before building, in one folder per change, grouped by month.

| File | Answers |
|---|---|
| 🎯 `1_intent.md` | Why are we doing this, and how will we know it worked? |
| 📐 `2_spec.md` | What changes, and what's left out? |
| 🗺️ `3_plan.md` | Which steps were agreed, and what proves each one? |

- 📂 **Where They Sit:** `YYYY/MM/<change>/`, using the date that starts the change's folder name, such as `2026/12/2026_12_28_slim_test/`.
- 👀 **Reviewing a PR?** Read the files in number order, and check a build's diff against `2_spec.md`.
- 🤖 **Who Writes Them:** Claude agrees them with the author before building, then [`git-create-pr`](../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) commits a cleaned copy and links it from the PR.
- ⏭️ **Most Changes:** a change that ships in one PR adds nothing here, since its ticket, issue or PR says why it was made. In this repo, a plan of 15 lines or more goes in a [GitHub issue](../../../.claude/rules/plan_issues.md).
- 📅 **Dated Records:** they show what was agreed at the time, so don't update them once their change is built and merged. The two from 2026-12-28 were committed with their change, rather than before it.
- 🔀 **Opting In:** this folder turns the behaviour on, so a repo without `docs/decisions/claude_change_plans/` commits no plans.
- 🌐 **Docs Sites:** if a tool publishes your `docs/` folder as a public site, exclude this folder from it.

## 🤝 Agreeing a Plan First

In this repo, a plan is committed only when it needs line-by-line review. One that a later Claude session will build from goes in a [GitHub issue](../../../.claude/rules/plan_issues.md) instead. A committed plan merges in its own PR, before any code is written. The status line in `3_plan.md` tracks it:

| Status | Meaning | Set by |
|---|---|---|
| `⏳ Approved, not built` | The approach is agreed once this merges, and the build hasn't merged | The plan PR |
| `✅ Built` | The change has merged | The build PR |

- 🙋 **Owner:** the plan PR's author builds it, unless that PR names someone else.
- 🔨 **Building:** ask Claude to build from the plan's folder. It works from the version on `main`, and stops if the plan no longer fits.

## 📜 Why

[ADR 0012](../adr/log/0012_selective_change_plans.md) records when a plan is committed and why, [ADR 0013](../adr/log/0013_plan_issues.md) why this repo's other plans go in issues, and [ADR 0010](../adr/log/0010_decisions_folder.md) why they sit here.
