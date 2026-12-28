# Spec: Plan-First PRs

**Source:** follow-up to [PR #695](https://github.com/paulf-999/ai-engineering-playbook/pull/695)

**Saved:** 2026-12-28 21:07 UTC · **Approved By:** maintainer · **Edits after Plan:** 1

> 📐 **Spec:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - **Choosing:** the saved plans rule says when to use two PRs, and `plan.md` records it.
  - **Plan PR:** `git-create-pr` commits only the three files, marked `⏳ Approved, not built`.
  - **Build Start:** branch from `main` after the merge, and stop if the plan no longer fits it.
  - **Build PR:** link the merged plan and set `✅ Built`, without copying the private plan over it.
  - **Finding the Plan:** the build works from the committed folder, so a teammate can do it.
- **Files Changed:**
  - **Rules:** `claude_saved_plans.md`, `_03_build_stage.md`
  - **Skill:** `SKILL.md`, `evals.yaml`, `skill.contract.yaml`
  - **Skill Phases:** `_phase1_gather.md`, `_phase2_execute.md`, and one line in `_implementation.md`
  - **Decisions:** new `0011_plan_first_prs.md`, ADR log `README.md`, change plans `README.md`
  - **Docs:** `_workflow.md`, `anthropic_ai_native_sdlc.md`, `context_cost.md` (generated)
- **Why:** two PRs for every plan was rejected, as it doubles reviews where the approach is clear.
- **Out of Scope:** scheduled runs, an index of unbuilt plans, new CI checks, always-on rules.
