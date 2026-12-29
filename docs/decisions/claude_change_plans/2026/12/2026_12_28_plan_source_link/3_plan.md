# Plan: Link Each Plan to Its Source

**Source:** follow-up to [PR #695](https://github.com/paulf-999/ai-engineering-playbook/pull/695)

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/plan_source_link

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** each saved intent, spec and plan links to the issue or ticket it came from.
- **Decisions Agreed:**
  - Put a line labelled `**Source:**` in all three files, not only `intent.md`.
  - Link Anthropic's AI-native SDLC article from `reference_material/`.
  - Link the source issue or ticket in the PR body too.
  - Write "private ticket" in place of a private link when the repo is public.
  - Leave the seven plans already committed as they are, since they're dated records.
- **Assumptions:**
  - Work that began in conversation says "none".
  - The article goes in the `reference_material/` README, as the summary page already links it.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Add the line to the three layouts. | Each layout in [`claude_saved_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/02_preferences/claude_saved_plans.md) shows it. | ✅ Done |
| 2 | Add the capture step to [`_01_plan_stage.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/01_standards/ai_sdlc_stages/_01_plan_stage.md). | The ticket route says to record its link. | ✅ Done |
| 3 | Update `git-create-pr` and its version. | Evals pass for these two cases: **Public Link:** it appears in all three committed files and the PR body. **Private Link, Public Repo:** the files say "private ticket", and the link appears nowhere. | ✅ Done |
| 4 | Add the article to the `reference_material/` README. | The link opens. | ✅ Done |
| 5 | Run all checks, then raise the PR. | `make test` and `pre-commit run --all-files` pass. | ✅ Done |
