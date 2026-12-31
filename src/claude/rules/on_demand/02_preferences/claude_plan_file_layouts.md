# 📐 Plan File Layouts

**Purpose:** the layouts of the `spec.md` and `plan.md` files saved once the user approves a plan.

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
```

## 📞 Called By

This rule is invoked by [`rules/on_demand/02_preferences/claude_saved_plans.md`](claude_saved_plans.md), before saving `spec.md` or `plan.md`.
