# Spec: Tidy the `docs/` Folder

**Saved:** 2026-12-28T19:21Z · **Approved By:** maintainer · **Edits after Plan:** 1

> 📐 **Spec:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - PR 1: an index table with Folder, What It Holds and Example columns; the template deleted.
  - PR 2: folder moved to `docs/other/rules_evidence/`, last in the index; `rules_measured.md` holds caveats, results, findings and one method.
  - It keeps the dbt outcome, review and cost results, and the Azure DevOps rerun.
  - PR 3: both folders moved, every path to them updated, and one index row for `decisions/`.
  - PR 3 adds ADR 0010, on the new path, which supersedes ADR 0009.
- **Files Changed:**
  - PR 1:
    - `docs/README.md`, which PRs 2 and 3 also edit
    - `docs/templates/togaf_project_template.md`
  - PR 2, evidence:
    - `rules_measured.md`, new
    - `dbt_before_and_after.md`, moved
    - `dbt_outcomes_measured.md` and `dbt_rules_measured.md`, merged
    - `airflow_`, `snowflake_`, `terraform_` and `ansible_rules_measured.md`, merged
    - `cicd_` and `azure_devops_rules_measured.md`, merged
  - PR 2, links:
    - `getting_started.md` and `implementation_overview.md`
    - `governance_audit.md` and `_persona_review.md`
  - PR 3, docs and rules:
    - everything in `docs/adr/` and `docs/claude_change_plans/`, moved
    - `docs/decisions/adr/log/0010_decisions_folder.md`, new
    - `.github/CONTRIBUTING.md` and `.github/pull_request_template.md`
    - `_workflow.md` and `anthropic_ai_native_sdlc.md`
    - `claude_saved_plans.md`
  - PR 3, code and tests:
    - `git-create-pr`: `_phase1_gather.md`, `_phase2_execute.md`, `evals.yaml`, contract version
    - `_git_pr_size_utils.sh` and `git_validate_risk_level.sh`
    - `test_adrs.py`, moved to match its docs folder
    - `test_git_validate_num_file_changes.py` and `test_git_validate_risk_level.py`
    - `maintenance/context_cost.md`, if its generated figures change
- **Why:** names should make sense beside their siblings, and #608 merged before it was reviewed.
- **Out of Scope:**
  - Changing PR #610, which will need its `docs/README.md` conflict fixed later.
  - Supporting the old change plans path in other repos.
  - Rerunning any measurement, or changing any style rule.
