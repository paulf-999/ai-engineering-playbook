# Spec: Slim the Test Suite

**Saved:** 2026-12-28T16:13Z\
**Approved By:** maintainer\
**Edits after Plan:** 1

> 📐 **spec.md:** This file describes WHAT a proposed change includes, and what it leaves out.

- **Change:**
  - **Rule Checks:** nine per-file tests loop over their files and report every failure together.
  - **Deletions:** the nine agreed tests, plus the three duplicates in the table below.
  - **Kaizen and Limits:** three tests become cases of one test, and 12 limit cases become 4.
  - **Install:** six repeated installs and one "no terminal" test merge into tests that remain.
  - **Makefile:** three virtualenv tests become one test with an `evals` and an `install` case.
- **Files Changed:**
  - **PRs 1–2:** [`test_rules_structure.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/claude/test_rules_structure.py)
  - **PR 3:** the seven files in the table below
  - **PR 4:** [`test_claude_install_config.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/test_claude_install_config.py), [`test_confirmation.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/claude_install_config/test_confirmation.py), [`test_makefile.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/test_makefile.py)
  - **PR 5:** the files holding the nine agreed tests, including [`test_rules_structure.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/claude/test_rules_structure.py)
  - **PR 5, Deleted:** `test_hook_log_folders.py`, with its row in [`tests/src/claude/README.md`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/claude/README.md)
- **Why:** fewer tests to maintain, as CI already runs the suite in about 16 seconds.
- **Out of Scope:** scripts, hooks, rules, the 5-second kaizen timeout test and any new test topic.

| PR 3 File | Edit |
|---|---|
| [`test_claude_run_kaizen_nightly.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/test_claude_run_kaizen_nightly.py) | Make three tests cases of `test_each_failure_logs_its_own_result` |
| [`test_claude_manage_plans.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/py/test_claude_manage_plans.py) | Delete duplicate `test_scratch_name_clash_is_reported_and_left` |
| [`test_git_validate_num_file_changes.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/git/test_git_validate_num_file_changes.py) | Cut three bad-limit cases to one |
| [`test_git_validate_num_line_changes.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/git/test_git_validate_num_line_changes.py) | Cut three bad-limit cases to one |
| [`test_git_validate_pr_growth.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/sh/git/test_git_validate_pr_growth.py) | Cut six bad-setting cases to two |
| [`test_markdown_title_case.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/test_markdown_title_case.py) | Fold duplicate `test_titles_skips_blockquotes` into the test above it |
| [`test_hook_enforcement_done_checks.py`](https://github.com/paulf-999/ai-engineering-playbook/blob/main/tests/src/claude/hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py) | Delete duplicate `test_a_change_this_session_made_is_blocked` |
