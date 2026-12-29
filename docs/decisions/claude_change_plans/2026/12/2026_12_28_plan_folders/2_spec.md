# Spec: Rename Change Plans and Group Them by Month

**Saved:** 2026-12-28 17:33 UTC\
**Approved By:** maintainer\
**Edits after Plan:** 0

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:** rename the folder, group it by month, and update everything that reads or names it.
- **Files Changed:**
  - **Plans:** [`README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/claude_change_plans/README.md), [`claude_saved_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/02_preferences/claude_saved_plans.md), `1_intent.md`, `2_spec.md`, `3_plan.md` (x2)
  - **Skill:** [`_phase1_gather.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_phase1_gather.md), [`_phase2_execute.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_phase2_execute.md), [`evals.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/evals.yaml), [`skill.contract.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/skill.contract.yaml)
  - **Size Check:** [`_git_pr_size_utils.sh`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/sh/git/_git_pr_size_utils.sh), [`test_git_validate_num_file_changes.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/git/test_git_validate_num_file_changes.py)
  - **ADRs:** new [`0009_claude_change_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0009_claude_change_plans.md), [`0008_shared_change_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0008_shared_change_plans.md), log [`README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/README.md)
  - **Docs:** [`CONTRIBUTING.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/.github/CONTRIBUTING.md), [`docs/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/README.md), [`_workflow.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/architecture/_workflow.md), [`anthropic_ai_native_sdlc.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/reference_material/core/anthropic_ai_native_sdlc.md)
- **Why:** only two plan folders exist, so both moves are cheapest now, in one go.
- **Out of Scope:** the text of existing plans, the private `_plans/` folders, an index of plans.
