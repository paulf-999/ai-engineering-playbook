# 📝 Claude Change Plans

**Purpose:** why each planned change was made and what was agreed, in one folder per change, grouped by month.

| File | Answers |
|---|---|
| 🎯 `1_intent.md` | Why are we doing this, and how will we know it worked? |
| 📐 `2_spec.md` | What changes, and what's left out? |
| 🗺️ `3_plan.md` | Which steps were agreed, and what proves each one? |

- 📂 **Where They Sit:** `YYYY/MM/<change>/`, using the date that starts the change's folder name, such as `2026/12/2026_12_28_slim_test/`.
- 👀 **Reviewing a PR?** Read the files in number order, then check the diff against `2_spec.md`.
- 🤖 **Who Writes Them:** Claude agrees them with the author before building, then [`git-create-pr`](../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) commits a cleaned copy and links it from the PR.
- ⏭️ **Small Fixes:** a change with no saved plan adds nothing here.
- 📅 **Dated Records:** they show what was agreed at the time, so don't update them once their change is built and merged.
- 🔀 **Opting In:** this folder turns the behaviour on, so a repo without `docs/decisions/claude_change_plans/` commits no plans.
- 🌐 **Docs Sites:** if a tool publishes your `docs/` folder as a public site, exclude this folder from it.

## 🤝 Agreeing a Plan First

A plan can merge in its own PR, before the build, when a teammate should agree the approach or the build runs out of hours. The status line in `3_plan.md` tracks it:

| Status | Meaning | Set by |
|---|---|---|
| `⏳ Approved, not built` | The approach is agreed once this merges, and the build hasn't merged | The plan PR |
| `✅ Built` | The change has merged | The build PR |

- 🙋 **Owner:** the plan PR's author builds it, unless that PR names someone else.
- 🔨 **Building:** ask Claude to build from the plan's folder. It works from the version on `main`, and stops if the plan no longer fits.

## 📜 Why

[ADR 0009](../adr/log/0009_claude_change_plans.md) records why plans are committed, [ADR 0010](../adr/log/0010_decisions_folder.md) why they sit here, and [ADR 0011](../adr/log/0011_plan_first_prs.md) why some merge first.
