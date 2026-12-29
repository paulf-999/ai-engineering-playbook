# Spec: Link Each Plan to Its Source

**Source:** follow-up to [PR #695](https://github.com/paulf-999/ai-engineering-playbook/pull/695)

**Saved:** 2026-12-28 20:54 UTC\
**Approved By:** maintainer\
**Edits after Plan:** 1

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - **Layouts:** add `**Source:** <full link, or "none">` near the top of all three files.
  - **Plan Stage:** record the ticket's link when a ticket starts the work.
  - **PR Copy:** keep the line, but write "private ticket" for a private link in a public repo.
  - **PR Body:** link the source issue or ticket, but leave out a private link in a public repo.
  - **Reference Material:** add the article beside the course in the Core list.
- **Files Changed:**
  - [`src/claude/rules/on_demand/02_preferences/claude_saved_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/02_preferences/claude_saved_plans.md)
  - [`src/claude/rules/on_demand/01_standards/ai_sdlc_stages/_01_plan_stage.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/01_standards/ai_sdlc_stages/_01_plan_stage.md)
  - [`src/claude/skills/_git_skills/git-create-pr/references/_phase1_gather.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_phase1_gather.md)
  - [`git-create-pr/evals.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/evals.yaml) (new checks) and [`git-create-pr/skill.contract.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/skill.contract.yaml) (version)
  - [`docs/target_architecture/reference_material/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/reference_material/README.md)
  - [`docs/target_architecture/reference_material/core/anthropic_ai_native_sdlc.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/reference_material/core/anthropic_ai_native_sdlc.md) (quote, added in review)
- **Why:** Anthropic's article says "All artifacts note the record ID", and our layouts don't.
- **Out of Scope:**
  - [`ai_sdlc_workflow.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md), which loads in every session.
  - A hook or test that forces the line to be present.
  - Writing the PR link back into Jira.
