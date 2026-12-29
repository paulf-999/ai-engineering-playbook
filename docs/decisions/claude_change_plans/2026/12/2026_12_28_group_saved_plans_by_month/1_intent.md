# Intent: Group Saved Plans by Year and Month

**Started:** 2026-12-28 17:43 UTC\
**Saved:** 2026-12-28 17:46 UTC\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem

`done/` holds about 133 plans in one flat list, which is slow to scan.

## Proposed Outcome

You open one month at a time, as PR #706 does for shared plans.

## Success

Every dated plan in a status folder sits in its month, with none lost.

## Constraints

Never overwrite or delete a plan, and keep `make install` filing them safely.

## Open Questions

None.
