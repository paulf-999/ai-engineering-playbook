# Spec: Group the Claude Guides in `docs/guides/claude/`

**Saved:** 2026-12-28 20:34 UTC · **Approved By:** maintainer · **Edits after Plan:** 0

> 📐 **Spec:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:** move the 7 pages and their 2 tests, then fix the links into and out of them.
- **Files Changed:** 19, or 20 if a commit hook regenerates `context_cost.md`:
  - Guides: the 3 parent pages, `_authoring_{agents,rules,skills}.md`, `_rule_classification.md`.
  - Tests: `test_ai_guardrails.py`, `test_config_by_topic.py`, to `tests/docs/guides/claude/`.
  - READMEs: `docs/guides/README.md`, `maintenance/README.md` and `src/claude/README.md`.
  - Docs: `CONTRIBUTING.md`, `rules_measured.md`, `governance_audit.md` and `_repo_review.md`.
  - Claude files: `guiding_principles.md`, `AGENT.md.template` and `rule.md.template`.
- **Why:** the three guides share one reader, a maintainer of the Claude setup.
- **Out of Scope:** rewording or renaming the guides, and moving the other three guides.
