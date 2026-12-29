# Intent: Limit Test Load and Warn about Long Claude Turns

**Started:** 2026-12-28 20:15 UTC\
**Saved:** 2026-12-28 20:28 UTC\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem

One `make test` starts 8 workers on 8 cores, which slows the machine and other sessions.
In 30 days, 89 of 784 test commands overlapped one in another session.
Leaving out question and plan prompts, 120 of 1,410 turns passed 5 minutes, and 36 passed 10.

## Proposed Outcome

Two sessions can test within 8 cores, and overruns get noticed.

## Success

A test run uses at most 4 workers, and a 10-minute turn triggers one pop-up.

## Constraints

The hook never blocks or slows Claude, and needs nothing extra installed.

## Open Questions

None.
