# Spec: Group Saved Plans by Year and Month

**Saved:** 2026-12-28 17:46 UTC\
**Approved By:** maintainer\
**Edits after Plan:** 0

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:** the rule saves by month, and the plan script finds, files and moves by month.
- **Files Changed:**
  - **Rule:** [`claude_saved_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/02_preferences/claude_saved_plans.md)
  - **Script:** [`claude_manage_plans.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/py/claude_manage_plans.py), [`test_claude_manage_plans.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/py/test_claude_manage_plans.py)
  - **Skill:** `git-create-pr`'s [`evals.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/evals.yaml) paths, and the version in [`skill.contract.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/skill.contract.yaml)
  - **Docs:** [`docs/target_architecture/architecture/_workflow.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/architecture/_workflow.md)
- **Why:** with only the rule changed, `clean_plans` would miss plans in month folders.
- **Out of Scope:** shared plans ([PR #706](https://github.com/paulf-999/ai-engineering-playbook/pull/706)), `_plans/archive/`, `_drafts/`, scratch `plans/`.
