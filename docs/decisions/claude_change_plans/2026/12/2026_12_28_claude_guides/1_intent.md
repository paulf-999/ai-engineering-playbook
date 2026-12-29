# Intent: Group the Claude Guides in `docs/guides/claude/`

**Started:** 2026-12-28 20:30 UTC\
**Saved:** 2026-12-28 20:34 UTC\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **intent.md:** Written before any work starts, this explains WHY a change is needed and how we'll know it worked.

## Problem

Three guides for maintaining the Claude setup sit in `docs/guides/` among general repo setup guides: the AI guardrails page, the authoring guide and the config-by-topic list.

## Proposed Outcome

A maintainer finds every Claude guide in one folder.

## Success

All three guides are in `docs/guides/claude/`, no file links to their old locations, and the repo's tests and checks pass.

## Constraints

Wording stays the same; only paths change, bar the new links in the guides index, `docs/guides/README.md`.

## Open Questions

None.
