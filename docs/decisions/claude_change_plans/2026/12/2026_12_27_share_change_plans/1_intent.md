# Intent: Share Change Plans

**Started:** 2026-12-27\
**Saved:** 2026-12-27\
**Decision:** accepted\
**Edits after Spec:** 0

> 🎯 **intent.md:** Written before any work starts, this explains WHY a change is needed and how we'll know it worked.

## Problem

- Plans stay in the author's own Claude folder.
- Reviewers can't see why a change was made, or check it against what was agreed.

## Proposed Outcome

Each planned change carries its intent, spec and plan in the repo, and its PR links to them.

## Success

- A reviewer can reach the reasoning from the PR in one click.
- The PR template doesn't grow, and no private detail is committed.

## Constraints

- [ADR 0003](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0003_pr_template_lightweight.md) keeps the PR template lightweight.
- Repos that haven't opted in must see no change.

## Open Questions

- Do the files help reviewers often enough to keep?
- Review this after five planned changes.
