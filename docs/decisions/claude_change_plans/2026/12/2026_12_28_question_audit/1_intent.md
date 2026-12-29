# Intent: Audit 100 of December's Questions

**Source:** none

**Started:** 2026-12-28T22:59Z\
**Saved:** 2026-12-28T23:09Z\
**Decision:** accepted\
**Edits after Spec:** 1

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem

Claude's dialog questions rose sharply between October and December.

- The maintainer usually picked the recommended option.
- That hints at needless questions, but agreeing with a suggestion doesn't prove it.

## Proposed Outcome

Claude stops asking the kinds of question the audit shows are needless.

## Success

The reworded rule beats the old wording in an A/B test (p < 0.01).
The user skipped the planned check of 20 labels.

## Constraints

Transcripts stay on this machine, and secrets are masked in anything saved.

## Open Questions

None.
