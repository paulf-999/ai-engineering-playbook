# Intent: Audit 100 of December's Questions

**Source:** none

**Started:** 2026-12-28T22:59Z\
**Saved:** 2026-12-28T23:09Z\
**Decision:** accepted\
**Edits after Spec:** 1

> 🎯 **intent.md:** Written before any work starts, this explains WHY a change is needed and how we'll know it worked.

## Problem

Claude's dialog questions rose sharply between October and December.

- The maintainer usually picked the recommended option.
- That hints at needless questions, but agreeing with a suggestion doesn't prove it.

## Proposed Outcome

Claude stops asking the kinds of question the audit shows are needless.

## Success

- The reworded rule beats the old wording in an A/B test (p < 0.01).
- The user skipped the planned check of 20 labels.

## Constraints

Transcripts stay on this machine, and secrets are masked in anything saved.

## Open Questions

None.
