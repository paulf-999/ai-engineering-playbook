# Group Saved Plans by Year and Month

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/group_saved_plans_by_month

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** private plans sit in `_plans/<status>/YYYY/MM/YYYY_MM_DD_<topic>/`.
- **Decisions Agreed:**
  - Group plans by year and month in all four status folders.
  - Move the 159 or so existing plans in those folders too.
  - Keep a plan with no date in its name directly in its status folder.
  - Claude merges the PR if its review is clean, every theme scores 8+ and CI is green.
- **Assumptions:**
  - The folder stays `_plans/`; `saved_plans/` appears only in the `git-create-pr` evals.
  - The folder name's date sets the month, so a status change keeps the same `YYYY/MM`.
  - Work starts from `main` once [PR #706](https://github.com/paulf-999/ai-engineering-playbook/pull/706) merges, since both change the same files.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Add script tests for filing, status moves, undated names, clashes and `list`. | They fail. | ✅ Done |
| 2 | Add a target-path helper to the script, and tidy emptied month folders. | Tests pass. | ✅ Done |
| 3 | Update the rule, evals, skill version and doc. | `make test` and pre-commit pass. | ✅ Done |
| 4 | Raise, review and merge the PR. | CI is green, and GitHub shows the PR as merged. | 🔄 In progress |
| 5 | You run `make clean_plans`, then `make install`. | Same plan count, none misfiled. | ⬜ To do |
