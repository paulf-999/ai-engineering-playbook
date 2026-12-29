# Spec: Group the Claude Guides in `docs/guides/claude/`

**Saved:** 2026-12-28 20:34 UTC\
**Approved By:** maintainer\
**Edits after Plan:** 2

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

## Change

- Move the [AI guardrails page](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/ai_guardrails.md), the [config-by-topic list](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/claude_config_by_topic.md), and the [authoring guide](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/authoring_guide.md) with its 4 child pages (7 pages in all) into `docs/guides/claude/`.
- Move the 2 tests that cover them, and fix every link to or from the moved pages.

## Files Changed

19, or 20 if a commit hook regenerates [`context_cost.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/context_cost.md):

- Guides: the AI guardrails page [`ai_guardrails.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/ai_guardrails.md), the config-by-topic list [`config_by_topic.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/claude_config_by_topic.md), and the authoring guide [`authoring_guide.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/authoring_guide.md) with its child pages `_authoring_{agents,rules,skills}.md` and [`_rule_classification.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/claude/authoring_guide/_rule_classification.md).
- Tests of the AI guardrails page and the config-by-topic list: [`test_ai_guardrails.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/docs/guides/claude/test_ai_guardrails.py), [`test_config_by_topic.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/docs/guides/claude/test_claude_config_by_topic.py), to `tests/docs/guides/claude/`.
- READMEs that link to the moved pages: [`docs/guides/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/README.md), [`maintenance/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/README.md) and [`src/claude/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/README.md).
- Docs that link to the moved pages: [`CONTRIBUTING.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/.github/CONTRIBUTING.md), [`rules_measured.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/other/rules_evidence/rules_measured.md), [`governance_audit.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/quality/governance_audit.md) and [`_repo_review.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/quality/quality_audit/_repo_review.md).
- Claude files that link to the moved pages: [`guiding_principles.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/01_standards/claude_config/guiding_principles.md), [`AGENT.md.template`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/_templates/AGENT.md.template) and [`rule.md.template`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/_templates/rule.md.template).

## Why

The AI guardrails, authoring and config-by-topic guides are all for a maintainer of the Claude setup.

## Out of Scope

Rewording or renaming the moved guides, and moving the getting started, Git branching and virtualenv guides, which are for every user of the repo.
