# Spec: Group the Claude Guides in `docs/guides/claude/`

**Saved:** 2026-12-28 20:34 UTC\
**Approved By:** maintainer\
**Edits after Plan:** 0

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:** move the 7 pages and their 2 tests, then fix the links into and out of them.
- **Files Changed:** 19, or 20 if a commit hook regenerates [`context_cost.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/context_cost.md):
  - Guides: the 3 parent pages, `_authoring_{agents,rules,skills}.md`, [`_rule_classification.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/authoring_guide/_rule_classification.md).
  - Tests: [`test_ai_guardrails.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/docs/guides/claude/test_ai_guardrails.py), [`test_config_by_topic.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/docs/guides/claude/test_claude_config_by_topic.py), to `tests/docs/guides/claude/`.
  - READMEs: [`docs/guides/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/README.md), [`maintenance/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/README.md) and [`src/claude/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/README.md).
  - Docs: [`CONTRIBUTING.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/.github/CONTRIBUTING.md), [`rules_measured.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/other/rules_evidence/rules_measured.md), [`governance_audit.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/quality/governance_audit.md) and [`_repo_review.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/quality/quality_audit/_repo_review.md).
  - Claude files: [`guiding_principles.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/01_standards/claude_config/guiding_principles.md), [`AGENT.md.template`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/_templates/AGENT.md.template) and [`rule.md.template`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/_templates/rule.md.template).
- **Why:** the three guides share one reader, a maintainer of the Claude setup.
- **Out of Scope:** rewording or renaming the guides, and moving the other three guides.
