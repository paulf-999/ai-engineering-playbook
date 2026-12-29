# 📤 Saved Plans

**Purpose:** where to keep a plan, with its `intent.md` and `spec.md`, once the user approves it, so approved plans aren't lost in plan mode's scratch folder, and how to track it until it ends.

- 🔗 **Spec Link:** open the plan's Spec section with a **spec.md** bullet linking the absolute path it will be saved to, marked "(saved on approval)".
- 📂 **Change Folder:** before starting work, make `_plans/active/YYYY/MM/YYYY_MM_DD_<topic>/` in your Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset), rather than in the repo you're working in.
  - **Month:** take `YYYY/MM` from the date in the folder's name, such as `2026/12/2026_12_01_add_login/`, and keep it when the status changes.
- ✂️ **Split It:** write the plan's Intent section to `intent.md` in the [layout below](#-intent-layout), its Spec section to `spec.md` under the [line below](#-spec-layout), and the rest to `plan.md`, which links to both. Wait until approval, since plan mode lets Claude write only its own plan file.
- 📝 **Copy in Full:** copy each section's text as approved, without shortening or rewording it.
- 📋 **Steps Table:** in `plan.md`, write the Plan section's numbered steps as a table with the columns `#`, `Step`, `Check` and `Status`, keeping each step's and check's wording. This is the one change of form allowed, and only in the saved `plan.md`, since the plan shown in plan mode keeps its numbered steps. Start each step at ⬜ To do, set it to 🔄 In progress when work on it starts, then ✅ Done when its check passes or ❌ Failed when it fails.
- ✏️ **Writing Style:** follow [`claude_writing_style.md`](../../always_on/02_preferences/claude_writing_style.md) in every section of all three files, from the plan's first draft, since saving copies its text unchanged.
- 🧩 **Stands Alone:** write each section for a reader with no context, assuming no knowledge.
  - **Terms:** explain acronyms, tools and files as well as new terms, using a child bullet where the 100-character limit leaves no room.
  - **References:** say what any issue, PR or earlier decision was about, rather than only citing it.
- ↩️ **Header Fields:** put each field under the H1, such as **Started**, on its own line, ending each line that another field directly follows with `\`, so they stay apart once rendered.
- 🎫 **Source Line:** put `**Source:** <full link, or "none">` under the H1 of all three files, linking the issue, ticket or PR the work came from, or "none" if it began in conversation.
- 🏷️ **Status Line:** put `**Plan Status:** 🟢 Active · updated <date>` under the source line of `plan.md`, and update the date whenever a step's status changes.
- 🌿 **Branch:** when you create the work's branch, add `**Branch:** <branch>` on the line below the status line, so `git-create-pr` can find the plan.
- 💬 **Description:** below those lines in `plan.md`, put `> 🗺️ **Plan:** This file lists HOW a change will be made, step by step, and what proves each step worked.`
- 📍 **Absolute Paths:** write the full path, such as `/Users/<you>/.claude/_plans/...`, since the Write tool would turn a `~` into a folder literally named `~`.
- 🔗 **Shared Copy:** in a repo with a `docs/decisions/claude_change_plans/` folder, `git-create-pr` commits a cleaned copy of the three files with the change. Keep working from the saved plan, and don't write there yourself, except when [building from a merged plan](#-one-pr-or-two).
- 🗑️ **Scratch Copy:** treat plan mode's own file as disposable once split, and don't refer to it again.

## 🔀 One PR or Two

A planned change ships in one PR, with its plan, unless a team needs the plan first:

- 🤝 **Two PRs:** merge the plan in one PR, then build from it in a second, when a teammate should agree the approach first or the build runs out of hours. This needs a repo with a `docs/decisions/claude_change_plans/` folder.
- 💬 **Settle It First:** if either case may apply, ask before submitting the plan for approval, and list the answer under **Decisions Agreed**.
- 🏷️ **Recording It:** for two PRs, name the first branch `feature/plan_<topic>`, add `**PRs:** two, plan first` below the branch line in `plan.md`, and raise the plan PR before building anything.
- 🔨 **After the Merge:** build from the merged files rather than the saved plan, as the [Build stage](../01_standards/ai_sdlc_stages/_03_build_stage.md#-build-from-a-merged-plan) sets out.
- ✅ **Finishing:** keep the saved plan 🟢 Active until the merged `3_plan.md` says `✅ Built`, then set it to ✅ Done.

## 🎯 Intent Layout

Write `intent.md` in this layout, with one to three lines per section and "none" for an empty one:

```markdown
# Intent: <topic>

**Source:** <full link, or "none">

**Started:** <UTC datetime>\
**Saved:** <UTC datetime>\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem
## Proposed Outcome
## Success
## Constraints
## Open Questions
```

- ✍️ **Recording:** fill in every field on saving, with **Started** as the time of the first conversation, taken from its transcript, or "unknown" when there isn't one.
- ↩️ **Line Breaks:** start each sentence on a new line.
- ✅ **Accepted:** approving a plan accepts its intent.
- 🗑️ **Closed:** when the user abandons a plan before approving it, save its intent in `_plans/dropped/YYYY/MM/YYYY_MM_DD_<topic>/` with `**Decision:** closed`, once plan mode allows writes, beside a short `plan.md` with status `🗑️ Dropped`.
- 🔢 **Edits:** add 1 to **Edits after Spec** for each change to `intent.md` after `spec.md` is first saved.
- ❓ **Open Questions:** list only minor or deferred points, since material choices are settled first.

## 📐 Spec Layout

Put these lines under the H1 of `spec.md`, filling in every field on saving:

```markdown
**Source:** <full link, or "none">

**Saved:** <UTC datetime>\
**Approved By:** <role>\
**Edits after Plan:** 0

> 📐 **Spec:** This file describes WHAT a proposed change includes, and what it leaves out.
```

- 👤 **Approved By:** give a role, such as maintainer, never a name.
- 🔢 **Edits:** add 1 to **Edits after Plan** for each change to `spec.md` after `plan.md` is first saved.

## 📏 Measures

These measures show whether capturing intent and the spec helps, and come from the fields above:

| Measure | Type | How to work it out |
|---|---|---|
| ⏱️ Time to a saved intent | Leading, an early sign | **Saved** minus **Started**, expected to be hours rather than weeks |
| 🌱 Survival rate | Lagging, seen later | Accepted intents divided by accepted plus closed intents |
| ✏️ Edits after spec | Lagging, seen later | The **Edits after Spec** count |
| 📐 Spec edits after the plan | Lagging, seen later | The **Edits after Plan** count |

## 🏷️ Statuses

Each status has its own folder in `_plans/`, holding its plans by year and month:

| Status | Folder | Set it when |
|---|---|---|
| 🟢 Active | `active/` | The user approves the plan |
| ⏸️ Parked | `parked/` | The user says to pause it |
| ✅ Done | `done/` | The last step passes its check |
| 🗑️ Dropped | `dropped/` | The user says to abandon it |

- 📦 **Moving:** move the plan's whole folder to the same `YYYY/MM` under its new status in the same turn as the status change, without overwriting one of the same name.
- 🔗 **Links:** link a plan's saved files to each other relatively, such as `[spec.md](spec.md)`, so a move keeps the links working.

## 📞 Called By

This rule is invoked by [`rules/always_on/01_standards/ai_sdlc_workflow.md`](../../always_on/01_standards/ai_sdlc_workflow.md), when writing a plan, if installed.
