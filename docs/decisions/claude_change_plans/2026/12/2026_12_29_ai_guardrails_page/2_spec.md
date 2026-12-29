# Spec: Make the AI Guardrails Guide Easier to Read

**Source:** <https://github.com/paulf-999/ai-engineering-playbook/issues/691>

**Saved:** 2026-12-29T10:28Z · **Approved By:** maintainer · **Edits after Plan:** 2

> 📐 **Spec:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - Main page: a short summary with verdict counts, Needs Work, Known Gaps, then a child link.
  - Child page: the key, the evidence note, the three tables and How These Were Scored.
  - Out-of-date fact 1: name the omitted Agent Skills spec check on the child page, as not rated.
  - Out-of-date fact 2: Claude makes lint required in `protect_main`, as the maintainer asked, so the text stays.
- **Files Changed:** 6, plus the repo's copies of this plan's intent, spec and plan files:
  - `docs/guides/claude/ai_guardrails.md` and the new `ai_guardrails/_all_guardrails.md`.
  - `tests/docs/guides/claude/test_ai_guardrails.py`, to read the child page and check the summary's counts.
  - `docs/guides/README.md`, to describe both pages.
  - `maintenance/README.md` and `governance_audit.md`, to link verdicts to the child page.
- **Why:** issue #691 asks for a better page, and its answer is currently buried.
- **Out of Scope:** fixing the weak guardrails, re-rating any row, and the blog post in #710.
