# Plan: Group the Claude Guides in `docs/guides/claude/`

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/claude_guides_folder

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** the guides for maintaining the Claude setup sit together in `docs/guides/claude/`.
- **Decisions Agreed:**
  - Move [`ai_guardrails.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/ai_guardrails.md), [`authoring_guide.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/authoring_guide.md), `authoring_guide/` and [`config_by_topic.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/claude_config_by_topic.md).
  - Ship it all as one PR, with the `oversized-pr` label if it goes over a cap.
  - Keep [`getting_started.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/getting_started.md) at the top level of `docs/guides/`, as new users need it first.
  - Give the new folder no README, so [`docs/guides/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/README.md) stays the only index.
- **Assumptions:**
  - The folder is named `claude/`.
  - Dated records in `docs/decisions/` stay as they are; none links to these pages.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Branch from up-to-date `main`, then move and update the 2 tests. | They fail, page missing. | ✅ Done |
| 2 | `git mv` the 7 pages and fix their outgoing links. | Both tests pass. | ✅ Done |
| 3 | Update the 10 files that point at the old paths. | `git grep` finds no old path. | ✅ Done |
| 4 | Run every check. | `make test`, `pre-commit run --all-files` and a relative-link scan pass. | ✅ Done |
| 5 | Open the PR. | CI passes, and `gh pr view` shows the reinstall note and any needed label. | 🔄 In progress |
