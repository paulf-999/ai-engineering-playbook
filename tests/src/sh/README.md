# 🐚 tests/src/sh

**Purpose:** what each test of the shell scripts in `src/sh/` checks.

## 📦 Install and Other Scripts

| Test | What it checks |
|---|---|
| 📦 [test_claude_install_config.py](test_claude_install_config.py) | The install script copies `src/claude/` into a Claude config directory, correcting links, after a typed `install`, and uninstalls it |
| 🗂️ [claude_install_config/test_file_handling.py](claude_install_config/test_file_handling.py) | The install's file libraries pick, render, compare and back up files, and delete old backups |
| ⌨️ [claude_install_config/test_confirmation.py](claude_install_config/test_confirmation.py) | Install confirmations accept only the exact word and explain each removal |
| ⚙️ [claude_install_config/test_settings.py](claude_install_config/test_settings.py) | The install merges hooks and deny rules into `settings.json`, strips dead hooks and keeps everything else |
| 📊 [test_claude_report_context_cost.py](test_claude_report_context_cost.py) | The context cost report tables each `src/claude/` file's tokens and when it loads |
| 📏 [test_claude_validate_always_on_budget.py](test_claude_validate_always_on_budget.py) | The always-on budget check caps context loaded every session |
| 🌙 [test_claude_run_kaizen_nightly.py](test_claude_run_kaizen_nightly.py) | The kaizen nightly script runs once a day, needs 5 new notes, refuses edits outside the rules, and opens a draft PR only on helps, logging every exit |
| 🧱 [test_script_structure.py](test_script_structure.py) | Every script and library in `src/sh/` and the bash script template follow the template's structure |
| 🤝 [test_shell_utils.py](test_shell_utils.py) | Shared shell helpers |

## 🌿 Git and PR Checks

| Test | What it checks |
|---|---|
| 🌿 [git/test_git_validate_branch_name.py](git/test_git_validate_branch_name.py) | The branch name pre-commit hook |
| 🔢 [git/test_git_validate_num_file_changes.py](git/test_git_validate_num_file_changes.py) | The file-count check skips generated files and `oversized-pr` PRs |
| 📏 [git/test_git_validate_num_line_changes.py](git/test_git_validate_num_line_changes.py) | The line-count check skips generated files and `oversized-pr` PRs |
| 🎈 [git/test_git_validate_pr_growth.py](git/test_git_validate_pr_growth.py) | The over-engineering verdict on files a PR rewrites and grows, which a reason in its description passes |
| 🚥 [git/test_git_validate_risk_level.py](git/test_git_validate_risk_level.py) | The risk-level check needs exactly one allowed level ticked and skips Dependabot |
| 🏷️ [git/test_git_validate_skill_versions.py](git/test_git_validate_skill_versions.py) | The skill version check fails a PR that changes a skill without bumping its contract version |
| 🚦 [git/test_git_validate_open_prs.py](git/test_git_validate_open_prs.py) | The open PR check limits an author to six PRs ready for review, leaving out drafts and Dependabot |
| 🔑 [git/test_git_validate_secret_scan.py](git/test_git_validate_secret_scan.py) | The PR secret scan ignores the PR's own exceptions and fails when its commits are missing |
