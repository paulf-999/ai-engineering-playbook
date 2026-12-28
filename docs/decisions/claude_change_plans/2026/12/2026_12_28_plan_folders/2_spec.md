# Spec: Rename Change Plans and Group Them by Month

**Saved:** 2026-12-28 17:33 UTC · **Approved By:** maintainer · **Edits after Plan:** 0

> 📐 **Spec:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:** rename the folder, group it by month, and update everything that reads or names it.
- **Files Changed:**
  - **Plans:** `README.md`, `claude_saved_plans.md`, `1_intent.md`, `2_spec.md`, `3_plan.md` (x2)
  - **Skill:** `_phase1_gather.md`, `_phase2_execute.md`, `evals.yaml`, `skill.contract.yaml`
  - **Size Check:** `_git_pr_size_utils.sh`, `test_git_validate_num_file_changes.py`
  - **ADRs:** new `0009_claude_change_plans.md`, `0008_shared_change_plans.md`, log `README.md`
  - **Docs:** `CONTRIBUTING.md`, `docs/README.md`, `_workflow.md`, `anthropic_ai_native_sdlc.md`
- **Why:** only two plan folders exist, so both moves are cheapest now, in one go.
- **Out of Scope:** the text of existing plans, the private `_plans/` folders, an index of plans.
