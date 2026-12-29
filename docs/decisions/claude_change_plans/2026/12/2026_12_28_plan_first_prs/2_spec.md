# Spec: Plan-First PRs

**Source:** follow-up to [PR #695](https://github.com/paulf-999/ai-engineering-playbook/pull/695)

**Saved:** 2026-12-28 21:07 UTC\
**Approved By:** maintainer\
**Edits after Plan:** 1

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - **Choosing:** the saved plans rule says when to use two PRs, and `plan.md` records it.
  - **Plan PR:** `git-create-pr` commits only the three files, marked `⏳ Approved, not built`.
  - **Build Start:** branch from `main` after the merge, and stop if the plan no longer fits it.
  - **Build PR:** link the merged plan and set `✅ Built`, without copying the private plan over it.
  - **Finding the Plan:** the build works from the committed folder, so a teammate can do it.
- **Files Changed:**
  - **Rules:** [`claude_saved_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/02_preferences/claude_saved_plans.md), [`_03_build_stage.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/01_standards/ai_sdlc_stages/_03_build_stage.md)
  - **Skill:** [`SKILL.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/SKILL.md), [`evals.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/evals.yaml), [`skill.contract.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/skill.contract.yaml)
  - **Skill Phases:** [`_phase1_gather.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_phase1_gather.md), [`_phase2_execute.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_phase2_execute.md), and one line in [`_implementation.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_implementation.md)
  - **Decisions:** new [`0011_plan_first_prs.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0011_plan_first_prs.md), ADR log [`README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/README.md), change plans [`README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/claude_change_plans/README.md)
  - **Docs:** [`_workflow.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/architecture/_workflow.md), [`anthropic_ai_native_sdlc.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/reference_material/core/anthropic_ai_native_sdlc.md), [`context_cost.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/context_cost.md) (generated)
- **Why:** two PRs for every plan was rejected, as it doubles reviews where the approach is clear.
- **Out of Scope:** scheduled runs, an index of unbuilt plans, new CI checks, always-on rules.
