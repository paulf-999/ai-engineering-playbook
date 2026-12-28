# 📝 Change Plans

**Purpose:** why each planned change was made and what was agreed, in one folder per change.

| File | Answers |
|---|---|
| 🎯 `intent.md` | Why are we doing this, and how will we know it worked? |
| 📐 `spec.md` | What changes, and what's left out? |
| 🗺️ `plan.md` | Which steps were agreed, and what proves each one? |

- 👀 **Reviewing a PR?** Start with `intent.md`, then check the diff against `spec.md`.
- 🤖 **Who Writes Them:** Claude agrees them with the author before building, then [`git-create-pr`](../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) commits a cleaned copy and links it from the PR.
- ⏭️ **Small Fixes:** a change with no saved plan adds nothing here.
- 📅 **Dated Records:** they show what was agreed at the time, so don't update them after merge.
- 🔀 **Opting In:** this folder turns the behaviour on, so a repo without `docs/change_plans/` commits no plans.
- 🌐 **Docs Sites:** if a tool publishes your `docs/` folder as a public site, exclude this folder from it.

[ADR 0008](../adr/log/0008_shared_change_plans.md) records why.
