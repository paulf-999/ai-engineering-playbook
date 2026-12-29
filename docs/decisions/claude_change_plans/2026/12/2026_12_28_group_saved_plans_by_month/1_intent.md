# Intent: Group Saved Plans by Year and Month

**Started:** 2026-12-28 17:43 UTC\
**Saved:** 2026-12-28 17:46 UTC\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **intent.md:** Written before any work starts, this explains WHY a change is needed and how we'll know it worked.

## Problem

`done/` holds about 133 plans in one flat list, which is slow to scan.

## Proposed Outcome

You open one month at a time, as [PR #706](https://github.com/paulf-999/ai-engineering-playbook/pull/706) does for shared plans.

## Success

Every dated plan in a status folder sits in its month, with none lost.

## Constraints

Never overwrite or delete a plan, and keep `make install` filing them safely.

## Open Questions

None.
