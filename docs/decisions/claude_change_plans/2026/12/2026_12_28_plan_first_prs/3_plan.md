# Plan-First PRs: Merge the Plan, Then Build from It

**Source:** follow-up to [PR #695](https://github.com/paulf-999/ai-engineering-playbook/pull/695)

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/plan_first_prs

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** a team can merge a change's plan in one PR, then build from it in a second.
- **Decisions Agreed:**
  - Make this the way forward, not a trial, covering the two-PR flow but no overnight scheduling.
  - Use two PRs when a teammate should agree the approach first, or the build runs out of hours.
  - Settle one PR or two before the plan is approved; all other changes keep one PR.
  - Track each build in `3_plan.md`, owned by the plan PR's author by default.
  - Once the plan PR merges, build from the version on `main`, not the author's private copy.
- **Assumptions:**
  - [ADR 0011](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0011_plan_first_prs.md) adds to [ADR 0010](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0010_decisions_folder.md) rather than replacing it, since the folder doesn't move.
  - This change ships as one PR, since the two-PR flow doesn't exist until it merges.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Add three evals: a plan PR, a build PR, and a teammate's build PR, which review added. | All fail against the current skill. | ✅ Done |
| 2 | Update the skill and bump it to 1.11.0, since PRs [#717](https://github.com/paulf-999/ai-engineering-playbook/issues/717) and [#719](https://github.com/paulf-999/ai-engineering-playbook/issues/719) took 1.9.0 and 1.10.0. | The new and existing plan evals pass. | ✅ Done |
| 3 | Update the two rules and the change plans README. | They agree on status wording and owner. | ✅ Done |
| 4 | Add [ADR 0011](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0011_plan_first_prs.md) and update the docs. | `make test` and `pre-commit run --all-files` pass. | ✅ Done |
| 5 | Raise the PR with its plan. | CI passes, and the diff matches the saved Spec. | 🔄 In progress |
