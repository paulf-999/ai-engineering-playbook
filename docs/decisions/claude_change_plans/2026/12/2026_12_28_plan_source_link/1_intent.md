# Intent: Link Each Plan to Its Source

**Source:** follow-up to [PR #695](https://github.com/paulf-999/ai-engineering-playbook/pull/695)

**Started:** 2026-12-28 20:46 UTC\
**Saved:** 2026-12-28 20:54 UTC\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem

The three files don't say which issue or ticket a change came from.

## Proposed Outcome

A reader opening any one of them can reach the original request.

## Success

New plans carry the line, and it survives the copy `git-create-pr` commits.

## Constraints

No private ticket link may reach a public repo, and always-on rules don't grow.

## Open Questions

None.
