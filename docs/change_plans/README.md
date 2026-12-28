# 📝 Change Plans

**Purpose:** why each planned change was made and what was agreed, in one folder per change.

| File | Answers |
|---|---|
| 🎯 `1_intent.md` | Why are we doing this, and how will we know it worked? |
| 📐 `2_spec.md` | What changes, and what's left out? |
| 🗺️ `3_plan.md` | Which steps were agreed, and what proves each one? |

- 👀 **Reviewing a PR?** Read the files in number order, then check the diff against `2_spec.md`.
- 🤖 **Who Writes Them:** Claude agrees them with the author before building, then [`git-create-pr`](../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) commits a cleaned copy and links it from the PR.
- ⏭️ **Small Fixes:** a change with no saved plan adds nothing here.
- 📅 **Dated Records:** they show what was agreed at the time, so don't update them after merge.
- 🔀 **Opting In:** this folder turns the behaviour on, so a repo without `docs/change_plans/` commits no plans.
- 🌐 **Docs Sites:** if a tool publishes your `docs/` folder as a public site, exclude this folder from it.

[ADR 0008](../adr/log/0008_shared_change_plans.md) records why.
