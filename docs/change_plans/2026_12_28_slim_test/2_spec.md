# Spec: Slim the Test Suite

**Saved:** 2026-12-28T16:13Z · **Approved By:** maintainer · **Edits after Plan:** 0

> 📐 **Spec:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - **Rule Checks:** nine per-file tests loop over their files and report every failure together.
  - **Deletions:** the nine agreed tests, plus the three duplicates in the table below.
  - **Kaizen and Limits:** three tests become cases of one test, and 12 limit cases become 4.
  - **Install:** six repeated installs and one "no terminal" test merge into tests that remain.
  - **Makefile:** three virtualenv tests become one test with an `evals` and an `install` case.
- **Files Changed:**
  - **PR 1:** `test_rules_structure.py`, which PR 2 also edits
  - **PR 2, Deleted:** `test_hook_log_folders.py`, with its row in `tests/src/claude/README.md`
  - **PR 2:** `test_hook_enforcement_` + `plan_sections.py`, `plan_review.py`, `done_checks.py`
  - **PR 2, Others:** the first six files in the table below
  - **PR 3:** `test_claude_install_config.py`, `test_confirmation.py`, `test_makefile.py`
- **Why:** fewer tests to maintain, as CI already runs the suite in about 16 seconds.
- **Out of Scope:** scripts, hooks, rules, the 5-second kaizen timeout test and any new test topic.

| PR 2 File | Edit |
|---|---|
| `test_claude_run_kaizen_nightly.py` | Make three tests cases of `test_each_failure_logs_its_own_result` |
| `test_claude_manage_plans.py` | Delete duplicate `test_scratch_name_clash_is_reported_and_left` |
| `test_git_validate_num_file_changes.py` | Cut three bad-limit cases to one |
| `test_git_validate_num_line_changes.py` | Cut three bad-limit cases to one |
| `test_git_validate_pr_growth.py` | Cut six bad-setting cases to two |
| `test_markdown_title_case.py` | Fold duplicate `test_titles_skips_blockquotes` into the test above it |
| `test_hook_enforcement_done_checks.py` | Delete duplicate `test_a_change_this_session_made_is_blocked` |
