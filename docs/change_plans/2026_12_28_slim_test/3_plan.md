# Plan: Slim the Test Suite

**Plan Status:** 🟢 Active · updated 2026-12-28
**Branch:** feature/loop_rule_checks

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** the suite drops from 1,157 cases to about 530, and from 292 functions to about 268.
- **Decisions Agreed:**
  - Do everything: collapse the per-rule checks, merge overlapping tests and delete duplicates.
  - Delete the two plan message layout tests and the saved plans wording test.
  - Delete the hook log folder test file, which holds two tests.
  - Delete four self-checks of simple helpers in `test_rules_structure.py`.
- **Assumptions:**
  - Three PRs, each branched from `main` in its own worktree, to fit the 200-line limit.
  - Work stops after each PR for your go-ahead.
  - The counts come from reading the code, so each step confirms its own.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Save this plan's three files. | All three exist in the change folder. | ✅ Done |
| 2 | PR 1: loop the nine rule checks. | 23 cases there, two broken rules both named, all pass. | ✅ Done |
| 3 | PR 2: delete, fold and trim. | 12 tests gone, 10 kaizen cases, 4 limit cases, all pass. | ⬜ To do |
| 4 | PR 3: merge install and Makefile tests. | Every merged assertion remains, and all pass. | ⬜ To do |

"All pass" means `make test` and `pre-commit run --all-files` both succeed before the PR.
