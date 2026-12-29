# Plan: Make the AI Guardrails Guide Easier to Read

**Source:** <https://github.com/paulf-999/ai-engineering-playbook/issues/691>

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-29\
**Branch:** feature/ai_guardrails_page

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** [`ai_guardrails.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/ai_guardrails.md) opens with what needs work, and a child page holds the rest.
- **Decisions Agreed:**
  - Make the page easier to read, without changing any guardrail.
  - Put the answer first, and move the three tables and scoring method to one child page.
  - Keep the 2026-12-23 scores, and correct only facts that are out of date.
  - Claude adds lint to the `protect_main` ruleset, so the page's claim becomes true.
- **Assumptions:**
  - The child page is [`docs/guides/claude/ai_guardrails/_all_guardrails.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/ai_guardrails/_all_guardrails.md).
  - The key moves with the tables, since only they use its labels.
  - The existing test stays where it is, and checks the child page instead.
  - If the move passes the 200-line PR limit, add the `oversized-pr` label and say why.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | In a new worktree, move the tables, key and scoring to the child. | Only links differ. | ✅ Done |
| 2 | Add the Agent Skills spec check to the child page. | It's named there as not rated. | ✅ Done |
| 3 | Rewrite the main page, answer first. | Its counts match the child's 42 verdicts. | ✅ Done |
| 4 | Update the test and links. | It fails without a hook's link, then all checks pass. | ✅ Done |
| 5 | Confirm lint is required, then raise the PR. | `gh api` lists lint, and the PR closes [#691](https://github.com/paulf-999/ai-engineering-playbook/issues/691). | 🔄 In progress |
