# Intent: Share Change Plans

**Started:** 2026-12-27\
**Saved:** 2026-12-27\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem

Plans stay in the author's own Claude folder.
Reviewers can't see why a change was made, or check it against what was agreed.

## Proposed Outcome

Each planned change carries its intent, spec and plan in the repo, and its PR links to them.

## Success

A reviewer can reach the reasoning from the PR in one click.
The PR template doesn't grow, and no private detail is committed.

## Constraints

ADR 0003 keeps the PR template lightweight.
Repos that haven't opted in must see no change.

## Open Questions

Do the files help reviewers often enough to keep? Review this after five planned changes.
