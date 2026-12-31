# 📤 Saved Plans

**Purpose:** where to keep a plan, with its `intent.md` and `spec.md`, once the user approves it, so approved plans aren't lost in plan mode's scratch folder, and how to track it until it ends.

- 🔗 **Spec Link:** open the plan's Spec section with a **spec.md** bullet linking the absolute path it will be saved to, marked "(saved on approval)".
- 🔎 **Self-Check:** before submitting a plan, check it against the scoring in [`hook_enforcement_plan_review.sh`](../../../hooks/02_preferences/hook_enforcement_plan_review.sh), and ask the user about any material choice they haven't made, rather than listing it under Assumptions.
- 📂 **Change Folder:** before starting work, make `_plans/active/YYYY/MM/YYYY_MM_DD_<topic>/` in your Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset), rather than in the repo you're working in.
  - **Month:** take `YYYY/MM` from the date in the folder's name, such as `2026/12/2026_12_01_add_login/`, and keep it when the status changes.
- ✂️ **Split It:** write the plan's Intent section to `intent.md` in the [layout below](#-intent-layout), its Spec section to `spec.md` in the [Spec layout](claude_plan_file_layouts.md#-spec-layout), and the rest to `plan.md` in the [Plan layout](claude_plan_file_layouts.md#-plan-layout), which links to both. Wait until approval, since plan mode lets Claude write only its own plan file.
- 📝 **Copy in Full:** copy each section's text as approved, without shortening or rewording it.
- 🔹 **Bullets:** in all three files, turn a paragraph of more than one sentence into a list, with a bullet for each sentence and its wording unchanged.
- 🔗 **Links:** in all three files, hyperlink each file, decision record, issue and PR they mention, adding links without changing the approved wording. Use the full GitHub URL on `main` for a repo file, and a relative link for the plan's own files, such as `[spec.md](spec.md)`, so a move keeps the links working. Leave a file that doesn't exist yet as plain text until it's merged.
- 🔠 **Headings:** in `spec.md` and `plan.md`, turn each top-level bold bullet into the level 2 heading its layout gives, start its text with a capital, and move its child bullets up a level. Leave out the **spec.md** link bullet.
- 🎯 **Intent Table:** in `intent.md`, write the whole Intent section as the one table its layout gives, with a numbered row per problem. Put the Success check that answers each problem in its last column, which stays blank for the outcome, constraints and open questions. Keep the wording, and put any child bullets, or several checks for one problem, in the same cell. Repeat a check that answers several problems, write "none" beside a problem with no check, and give a check with no problem its own **Other Check** row, with "none" as its content. Put text introducing either list as a whole above the table.
- 🤝 **Decisions and Assumptions:** in `plan.md`, write each as a table, with the columns `#` and `Decision`, or `#` and `Assumption`. Give each item a row, keeping its wording and putting any child bullets in the same cell.
- 📋 **Steps Table:** in `plan.md`, write the Plan section's numbered steps as a table with the columns `#`, `Step`, `Check` and `Status`, keeping each step's and check's wording. Apart from links and bullets, the headings and the tables these rules describe are the only changes of form allowed, and only in the saved files, since the plan shown in plan mode keeps its bold bullets and numbered steps. Start each step at ⬜ To do, set it to 🔄 In progress when work on it starts, then ✅ Done when its check passes or ❌ Failed when it fails.
- 📊 **Quality Score:** end `spec.md` and `plan.md` with their own score from the plan review hook, such as "9/10", then the findings that open with its theme's name as bullets, or "none". In `plan.md`, also give the writing style and decisions scores, each with its findings. Use the scores the hook gave for the approved version, and don't update them later.
  - **Finding Them:** they start "Plan review scores:". If approval started a new session, look in the earlier session's transcript for the last `hook_additional_context` entry with that text, and use it only if it scored the approved version.
  - **No Scores:** write "not reviewed" if the hook didn't score the approved version, such as for a plan under 30 lines or a failed review.
- ✏️ **Writing Style:** follow [`claude_writing_style.md`](../../always_on/02_preferences/claude_writing_style.md) in every section of all three files, from the plan's first draft, since saving copies its text unchanged.
- 🧩 **Stands Alone:** write each section for a reader with no context, assuming no knowledge. Explain acronyms, tools and files as well as new terms, and say what any issue, PR or earlier decision was about. Use a child bullet where the 100-character limit leaves no room.
  - **Read Separately:** name things again in each of the three files, since a reader may open only one. The Plan's steps can rely on the Executive Summary, as both go in `plan.md`.
  - **Name, Then Count:** say which items you mean before "the 7 pages", "the other guides" or "the section". A Plan step can say what an item is without its file name, such as "the tests for those guides".
  - **Success Answers Problem:** say how we'd see the Problem is gone, before any general check such as "tests pass".
- ↩️ **Header Fields:** put each field under the H1, such as **Started**, on its own line, ending each line that another field directly follows with `\`, so they stay apart once rendered.
- 🎫 **Source Line:** in all three files, link the issue, ticket or PR the work came from, or the one raised for it, or write "none" if there isn't one.
- 🏷️ **Status Line:** in `plan.md`, change the **Updated** date whenever a step's status changes.
- 🌿 **Branch:** when you create the work's branch, add `**Branch:** <branch>` on the line below the updated line, so `git-create-pr` can find the plan.
- 📍 **Absolute Paths:** write the full path, such as `/Users/<you>/.claude/_plans/...`, since the Write tool would turn a `~` into a folder literally named `~`.
- 🔗 **Shared Copy:** in a repo with a `docs/decisions/claude_change_plans/` folder, `git-create-pr` commits a cleaned copy of the three files only for a [plan-first change](#-one-pr-or-two). Keep working from the saved plan, and don't write there yourself, except when [building from a merged plan](#-one-pr-or-two).
- 🗑️ **Scratch Copy:** treat plan mode's own file as disposable once split, and don't refer to it again.

## 🧾 Where the Why Goes

Give the full reasons for a change once, in the first of the records below that fits. With a ticket or issue, the PR's "Why" sums them up in a line and links it. If the ticket is private and the repo public, the PR leaves out its link and number and gives the full reasons itself, while the saved plan's **Source** line keeps the link.

| Record | When |
|---|---|
| 🎫 Jira ticket | The team already raises one per change |
| 🐙 GitHub issue | The change needs discussion, or will be built later |
| 🔀 The PR's "Why" | Any other change |

- 👀 **New Ticket or Issue:** show the user its text before posting it, then put its link on the plan's **Source** line, which `git-create-pr` links from the PR.

## 🔀 One PR or Two

A planned change ships in one PR, and its plan stays out of the repo, unless others need the plan first:

- 🤝 **Two PRs:** merge the plan in one PR, then build from it in a second, when the plan itself needs line-by-line review or a later Claude session will build from the agreed version. This needs a repo with a `docs/decisions/claude_change_plans/` folder.
- 💬 **Settle It First:** if either case may apply, ask before submitting the plan for approval, and list the answer under **Decisions Agreed**.
- 🏷️ **Recording It:** for two PRs, name the first branch `feature/plan_<topic>`, add `**PRs:** two, plan first` below the branch line in `plan.md`, and raise the plan PR before building anything.
- 🔨 **After the Merge:** build from the merged files rather than the saved plan, as the [Build stage](../01_standards/ai_sdlc_stages/_03_build_stage.md#-build-from-a-merged-plan) sets out.
- ✅ **Finishing:** keep the saved plan 🟢 Active until the merged `3_plan.md` says `✅ Built`, then set it to ✅ Done.

## 🎯 Intent Layout

Write `intent.md` in this layout, with one to three lines per cell, and "none" for an empty section:

```markdown
# Intent: <topic>

**Source:** <full link, or "none">

**Started:** <YYYY-MM-DD - HH:MM (GMT)>\
**Saved:** <YYYY-MM-DD - HH:MM (GMT)>\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **intent.md:** Written before any work starts, this explains WHY a change is needed and how we'll know it worked.

| Section | Content | How We'll Know It's Fixed |
|---|---|---|
| 🧩 **Problem 1** | <problem> | <success check, or "none"> |
| 🎯 **Proposed Outcome** | <outcome> | |
| 🚧 **Constraints** | <constraints> | |
| ❓ **Open Questions** | <questions> | |
```

- ✍️ **Recording:** fill in every field on saving, with **Started** as the time of the first conversation, taken from its transcript, or "unknown" when there isn't one.
- ✅ **Decision:** approving a plan accepts its intent. When the user abandons a plan before approving it, save its intent in `_plans/dropped/YYYY/MM/YYYY_MM_DD_<topic>/` with `**Decision:** closed`, once plan mode allows writes, beside a short `plan.md` with status `🗑️ Dropped`.
- 🔢 **Edits:** add 1 to **Edits after Spec** for each change to `intent.md` after `spec.md` is first saved, and to **Edits after Plan** for each change to `spec.md` after `plan.md` is first saved.
- ❓ **Open Questions:** list only minor or deferred points, since material choices are settled first.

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

## 📚 Read on Demand

[`_on_demand/02_preferences/claude_plan_file_layouts.md`](claude_plan_file_layouts.md), in your Claude config directory, before saving `spec.md` or `plan.md`.

## 📞 Called By

This rule is invoked by [`rules/always_on/01_standards/ai_sdlc_workflow.md`](../../always_on/01_standards/ai_sdlc_workflow.md), when writing a plan, if installed.
