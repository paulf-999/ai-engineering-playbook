# Share Change Plans

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/share_change_plans

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** planned changes carry their reasoning into the repo and the PR.
- **Decisions Agreed:** commit all three files in one folder per change, and link to them rather than paste them.
- **Assumptions:** a `docs/change_plans/` folder is how a repo opts in, and the three files don't count towards the PR size limits.

## Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Teach `git-create-pr` to clean, check, commit and link the files. | The shared and unshared plan evals pass. | ✅ Done |
| 2 | Leave the three files out of the PR size limits. | Tests show only those files are exempt. | ✅ Done |
| 3 | Record the decision and explain the folder. | [ADR 0008](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0008_shared_change_plans.md) and the folder's README exist. | ✅ Done |
| 4 | Run every check. | `make test` and `pre-commit run --all-files` pass. | ✅ Done |
