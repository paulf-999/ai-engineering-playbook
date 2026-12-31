# 📐 Plan File Layouts

**Purpose:** the layouts of the `spec.md` and `plan.md` files saved once the user approves a plan, and the measures worked out from a saved plan's fields.

## 📐 Spec Layout

Write `spec.md` in this layout, filling in every field on saving, with "none" for an empty section:

```markdown
# Spec: <topic>

**Source:** <full link, or "none">

**Saved:** <YYYY-MM-DD - HH:MM (GMT)>\
**Approved By:** <role, such as maintainer, never a name>\
**Edits after Plan:** 0

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

## Change
## Files Changed
## Why
## Out of Scope
## Quality Score

- **Spec:** <score>/10, no findings
```

## 🪜 Plan Layout

Write `plan.md` in this layout, with "none" for an empty section, and tables under `## Decisions Agreed`, `## Assumptions` and `## Plan`:

```markdown
# Plan: <topic>

**Source:** <full link, or "none">

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** <date>

See [intent.md](intent.md) and [spec.md](spec.md).

## Outcome
## Decisions Agreed
## Assumptions
## Plan
## Quality Score

- **Plan:** <score>/10, no findings
- **Writing Style:** <score>/10, no findings
- **Decisions:** <score>/10, no findings
```

## 📊 Quality Score

End `spec.md` and `plan.md` with their scores from the plan review hook for the approved version, and don't update them later:

- ✍️ **One Bullet per Score:** give each file its own score, such as "**Plan:** 8/10, no findings", and give `plan.md` the writing style and decisions scores too.
- 🚩 **Findings:** if any open with that theme's name, put them in child bullets instead of "no findings".
- 🔎 **Finding Them:** the hook's text starts "Plan review scores:". If approval started a new session, look in the earlier session's transcript for the last `hook_additional_context` entry with that text, and use it only if it scored the approved version.
- 🚫 **No Scores:** write "not reviewed" if the hook didn't score the approved version, such as for a plan under 30 lines or a failed review.

## 📏 Measures

These measures show whether capturing intent and the spec helps, and come from the fields in `intent.md` and `spec.md`:

| Measure | Type | How to work it out |
|---|---|---|
| ⏱️ Time to a saved intent | Leading, an early sign | **Saved** minus **Started**, expected to be hours rather than weeks |
| 🌱 Survival rate | Lagging, seen later | Accepted intents divided by accepted plus closed intents |
| ✏️ Edits after spec | Lagging, seen later | The **Edits after Spec** count |
| 📐 Spec edits after the plan | Lagging, seen later | The **Edits after Plan** count |

## 📞 Called By

This rule is invoked by [`rules/on_demand/02_preferences/claude_saved_plans.md`](claude_saved_plans.md), before saving `spec.md` or `plan.md`, or working out the measures.
