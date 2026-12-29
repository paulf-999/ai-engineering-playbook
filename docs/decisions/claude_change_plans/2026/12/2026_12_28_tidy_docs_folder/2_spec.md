# Spec: Tidy the `docs/` Folder

**Saved:** 2026-12-28T19:21Z\
**Approved By:** maintainer\
**Edits after Plan:** 1

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - PR 1: an index table with Folder, What It Holds and Example columns; the template deleted.
  - PR 2: folder moved to `docs/other/rules_evidence/`, last in the index; [`rules_measured.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/other/rules_evidence/rules_measured.md) holds caveats, results, findings and one method.
  - It keeps the dbt outcome, review and cost results, and the Azure DevOps rerun.
  - PR 3: both folders moved, every path to them updated, and one index row for `decisions/`.
  - PR 3 adds [ADR 0010](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0010_decisions_folder.md), on the new path, which supersedes [ADR 0009](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0009_claude_change_plans.md).
- **Files Changed:**
  - PR 1:
    - [`docs/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/README.md), which PRs 2 and 3 also edit
    - `docs/templates/togaf_project_template.md`
  - PR 2, evidence:
    - [`rules_measured.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/other/rules_evidence/rules_measured.md), new
    - [`dbt_before_and_after.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/other/rules_evidence/dbt_before_and_after.md), moved
    - `dbt_outcomes_measured.md` and `dbt_rules_measured.md`, merged
    - `airflow_`, `snowflake_`, `terraform_` and `ansible_rules_measured.md`, merged
    - `cicd_` and `azure_devops_rules_measured.md`, merged
  - PR 2, links:
    - [`getting_started.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/guides/getting_started.md) and [`implementation_overview.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/implementation_overview.md)
    - [`governance_audit.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/quality/governance_audit.md) and [`_persona_review.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/quality/quality_audit/_persona_review.md)
  - PR 3, docs and rules:
    - everything in `docs/adr/` and `docs/claude_change_plans/`, moved
    - [`docs/decisions/adr/log/0010_decisions_folder.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/decisions/adr/log/0010_decisions_folder.md), new
    - [`.github/CONTRIBUTING.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/.github/CONTRIBUTING.md) and [`.github/pull_request_template.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/.github/pull_request_template.md)
    - [`_workflow.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/architecture/_workflow.md) and [`anthropic_ai_native_sdlc.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/reference_material/core/anthropic_ai_native_sdlc.md)
    - [`claude_saved_plans.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/rules/on_demand/02_preferences/claude_saved_plans.md)
  - PR 3, code and tests:
    - `git-create-pr`: [`_phase1_gather.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_phase1_gather.md), [`_phase2_execute.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/references/_phase2_execute.md), [`evals.yaml`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/claude/skills/_git_skills/git-create-pr/evals.yaml), contract version
    - [`_git_pr_size_utils.sh`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/sh/git/_git_pr_size_utils.sh) and [`git_validate_risk_level.sh`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/src/sh/git/git_validate_risk_level.sh)
    - [`test_adrs.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/docs/decisions/adr/test_adrs.py), moved to match its docs folder
    - [`test_git_validate_num_file_changes.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/git/test_git_validate_num_file_changes.py) and [`test_git_validate_risk_level.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/git/test_git_validate_risk_level.py)
    - [`maintenance/context_cost.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/maintenance/context_cost.md), if its generated figures change
- **Why:** names should make sense beside their siblings, and [#608](https://github.com/paulf-999/ai-engineering-playbook/issues/608) merged before it was reviewed.
- **Out of Scope:**
  - Changing [PR #610](https://github.com/paulf-999/ai-engineering-playbook/pull/610), which will need its [`docs/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/README.md) conflict fixed later.
  - Supporting the old change plans path in other repos.
  - Rerunning any measurement, or changing any style rule.
