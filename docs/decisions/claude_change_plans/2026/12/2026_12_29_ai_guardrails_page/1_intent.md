# Intent: Make the AI Guardrails Guide Easier to Read

**Source:** <https://github.com/paulf-999/ai-engineering-playbook/issues/691>

**Started:** 2026-12-29T10:22Z\
**Saved:** 2026-12-29T10:28Z\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **Intent:** This file is written before any work starts. It explains the problem a change should solve and how we'll know it worked, so you can judge whether the change is worth making before reading how it's done.

## Problem

The 15 guardrails needing work start at line 79, below three 8-column tables.

## Proposed Outcome

A maintainer sees what to fix first without scrolling past 42 ratings.

## Success

Needs Work is the first table on the page, and no rating is lost or changed.

## Constraints

`make test` and `pre-commit run --all-files` pass, and every hook stays linked.

## Open Questions

None.
