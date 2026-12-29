# Intent: Plan-First PRs

**Source:** follow-up to [PR #695](https://github.com/paulf-999/ai-engineering-playbook/pull/695)

**Started:** 2026-12-28 20:43 UTC\
**Saved:** 2026-12-28 21:07 UTC\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **intent.md:** Written before any work starts, this explains WHY a change is needed and how we'll know it worked.

## Problem

Plans are committed with the finished code, too late for teammates to shape them.

## Proposed Outcome

Teammates agree the approach first, and any session can build from `main`.

## Success

A plan PR holds only plan files, and its build PR links them and marks them built.

## Constraints

No new always-on text, and repos without the plans folder see no change.

## Open Questions

How to schedule out-of-hours builds, left for a later change.
