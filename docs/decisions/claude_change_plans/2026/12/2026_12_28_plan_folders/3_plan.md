# Rename Change Plans and Group Them by Month

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/claude_change_plans

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** shared plans sit in `docs/claude_change_plans/YYYY/MM/<change>/`.
- **Decisions Agreed:**
  - Rename `docs/change_plans/` to `docs/claude_change_plans/`.
  - Group by year, then month number, and keep each change's full dated folder name.
  - Move the two existing plan folders, all in one PR.
  - Record the change in a new [ADR 0009](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0009_claude_change_plans.md), which supersedes [ADR 0008](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0008_shared_change_plans.md).
  - Recognise only the new folder name, so a repo using the old one must rename it.
- **Assumptions:**
  - Year and month come from the folder name's date, not the PR's date.
  - The PR needs the `oversized-pr` label: about 25 files, mostly moves, against a limit of 20.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Update the size-check tests, then its pattern. | The tests fail, then pass. | ✅ Done |
| 2 | `git mv` the README and plan folders. | Git shows six pure renames. | ✅ Done |
| 3 | Update the skill to 1.7.0, and the rule. | Its plan evals and version check pass. | ✅ Done |
| 4 | Add [ADR 0009](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0009_claude_change_plans.md) and update the docs. | Only dated records name the old path. | ✅ Done |
| 5 | Raise the PR, its own plan in `2026/12/`. | `make test`, pre-commit and CI pass. | 🔄 In progress |
