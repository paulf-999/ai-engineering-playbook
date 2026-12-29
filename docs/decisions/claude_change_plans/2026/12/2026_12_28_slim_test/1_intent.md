# Intent: Slim the Test Suite

**Started:** 2026-12-28T16:06Z\
**Saved:** 2026-12-28T16:13Z\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem

1,157 cases looks excessive, and 621 come from one file repeating checks per rule.

## Proposed Outcome

Each behaviour is tested once, and a case count reflects real checks.

## Success

About 530 cases pass, and every hook, CI check and install promise keeps a test.

## Constraints

Only files under `tests/` change, and a failure still names each bad file.

## Open Questions

None.
