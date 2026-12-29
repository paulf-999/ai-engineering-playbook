# Plan: Slim the Test Suite

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** ✅ Done\
**Updated:** 2026-12-28\
**Branch:** feature/delete_agreed_tests

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** the suite drops from 1,157 cases to about 530, and from 292 functions to about 268.
- **Decisions Agreed:**
  - Do everything: collapse the per-rule checks, merge overlapping tests and delete duplicates.
  - Delete the two plan message layout tests and the saved plans wording test.
  - Delete the hook log folder test file, which holds two tests.
  - Delete four self-checks of simple helpers in [`test_rules_structure.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/claude/test_rules_structure.py).
  - Split the work into a few more PRs, ordered from least to most risky.
- **Assumptions:**
  - Each PR branches from `main` in its own worktree, once the one before it has merged.
  - Work stops after each PR for your go-ahead.
  - The counts come from reading the code, so each step confirms its own.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Save this plan's three files. | All three exist in the change folder. | ✅ Done |
| 2 | PR 1: loop the four checks that read one rule at a time. | 736 cases, broken rules all named, all pass. | ✅ Done |
| 3 | PR 2: loop the five checks that compare files. | 561 cases with a new crash test, broken rules all named, all pass. | ✅ Done |
| 4 | PR 3: fold and trim overlapping tests. | 549 cases, 3 duplicates gone, 10 kaizen cases, 4 limit cases, all pass. | ✅ Done |
| 5 | PR 4: merge install and Makefile tests. | 541 cases, every merged assertion remains, and all pass. | ✅ Done |
| 6 | PR 5: delete the nine agreed tests. | 532 cases, only those nine are gone, and all pass. | ✅ Done |

"All pass" means `make test` and `pre-commit run --all-files` both succeed before the PR.
