# Spec: Audit 100 of December's Questions

**Source:** none

**Saved:** 2026-12-28T23:09Z\
**Approved By:** maintainer\
**Edits after Plan:** 1

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:** label each sampled question, then propose rewordings for the common needless kinds.
  - **Needed:** only you could decide it, and the options led to different work.
  - **Already Answered:** a rule, memory note or earlier reply settled it.
  - **Safe Default:** minor and easy to undo, so Claude could have stated an assumption.
  - **Unclear:** the transcript doesn't show enough to tell.
- **Files Changed:**
  - A private session note, kept outside the repo: labels, reasons and totals.
  - [`src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md): possibly "Settle Decisions".
  - [`src/claude/rules/always_on/01_standards/behaviour.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/always_on/01_standards/behaviour.md): possibly "Deciding".
  - [`src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh): the same definition.
  - [`src/claude/rules/evals.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/evals.yaml): one A/B test case for each approved rewording.
- **Why:** labels show which questions to stop asking; raw counts can't.
- **Out of Scope:** a new skill, hook, schedule or reminder, and questions asked in plain text.
