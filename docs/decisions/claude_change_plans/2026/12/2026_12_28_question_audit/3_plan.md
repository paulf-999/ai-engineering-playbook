# Plan: Audit 100 of December's Questions

**Source:** none

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/fewer_needless_questions

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** a labelled sample showing which of Claude's questions you didn't need to be asked.
- **Decisions Agreed:**
  - Run a one-off audit of about 100 of December's 300 dialog questions.
  - Propose a change for each needless kind covering 10 or more of the 100, with no cap.
  - Reword existing rule bullets only, and add no new ones.
  - Undo any approved rewording that its A/B test doesn't show to help.
  - Skip the 20-question label check.
  - Match the plan review hook's definition to the reworded rule.
  - Leave the "settled by your own request" kind alone, though it passed the threshold.
- **Assumptions:**
  - A random sample is fair, though most questions come from this repo.
  - Claude labels in this session, with no subagents.
  - Matching on 16 of your 20 labels is close enough to trust the rest.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Draw 100 questions with a fixed random seed, using a throwaway script in the scratchpad. Mask secrets by reusing [`capture_session_prompts.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) from `claude-capture-session-prompts`. | 100 unique questions, each with its context, and your answers held separately. | ✅ Done |
| 2 | Label each from its context and the rules in force that day, before looking at your answer. | Every question has one label and a one-line reason, and the totals add up to 100. | ✅ Done |
| 3 | Give you 20 random questions to label, without showing Claude's labels. | 16 or more match; if not, fix the definitions, relabel and check 20 more. | ⏭️ Skipped by the user |
| 4 | Report the patterns, and draft a rewording for each needless kind with 10 or more. | You approve each diff before any edit; if no kind reaches 10, stop here. | ✅ Done |
| 5 | Apply approved rewordings, and A/B test each with a case in [`src/claude/rules/evals.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/evals.yaml). An A/B test runs one prompt with and without the rewording, and compares the results. It "helps" if Claude does clearly better with it (p < 0.01, so unlikely to be chance). | Each case "helps" or is undone; `make test` and `pre-commit run --all-files` pass. | ✅ Done |
