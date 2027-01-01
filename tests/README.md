# 🧪 Tests

**Purpose:** [where a new test goes](#-adding-a-test), [how to run every test](#️-running), [which to keep](#️-which-tests-to-keep) and [what's here](#-whats-here), for anyone adding or changing one.

## ➕ Adding a Test

- 🪞 **Path:** mirror the path of the file it checks, so tests for `src/sh/git/git_validate_num_file_changes.sh` live in `tests/src/sh/git/test_git_validate_num_file_changes.py`.
- 🏷️ **Name:** `test_<what it checks>.py`, whose prefix a pre-commit hook enforces.
- 🤝 **Shared Helpers:** put code several tests share in a module starting with `_`, such as `_paths.py`, which isn't a test itself.
  - **Importable:** `pythonpath = ["tests"]` in `pyproject.toml` lets any test import them by name.
  - **Stand-In Commands:** write a fake `gh` or `claude` with [`_stubs.py`](_stubs.py), since macOS can take seconds to scan each new executable.
- 🍂 **Same PR:** when a PR changes a script, also:
  - Update its tests, and delete those for removed behaviour.
  - Keep names describing what the code does now.
  - Update the folder's README row.

## ▶️ Running

`make test` runs every test, in parallel across CPU cores. Pre-commit hooks don't run tests, so it's a separate part of [Done means](../CLAUDE.md).

## 🏷️ Which Tests to Keep

| Keep or delete | When | Examples |
|---|---|---|
| ✅ Keep | It protects a core promise of a hook or CI check, or a common path | Blocking a bad commit; main options, common edge cases, clear error messages |
| 🗑️ Delete | It's neither | A rare edge case, a cosmetic check |

- 🔴 **Core:** cover the happy path, each failure that blocks, and both sides of any limit, such as exactly at a cap and one over it.
- 🧱 **Shared Helpers:** test them once in `tests/src/sh/test_shell_utils.py`, and give each script that uses them one test that it calls them correctly.
- ➕ **New Examples:** add one only if it proves something the others don't.
- 🐛 **Bug Fixes:** add one regression test.

Test variants in one function:

| Each example runs | How to test it |
|---|---|
| ⚡ A function that runs instantly | Loop over the examples in one case with `assert_no_problems` from [`_problems.py`](_problems.py), which names every bad one |
| 🐚 A script or hook | Use parametrised cases, which run in parallel |

The [tests checklist](../maintenance/quality/quality_rubrics/_repo.md#-rules-and-tests-checklists) catches duplicates and layout-only tests at each regular review.

## 📁 What's Here

[`src/claude/`](src/claude/README.md), [`src/py/`](src/py/README.md) and [`src/sh/`](src/sh/README.md) each list their tests and what they check. Some others:

| Test | What it checks |
|---|---|
| 🔌 [`test_claude_kaizen_plugin.py`](plugins/claude-kaizen/test_claude_kaizen_plugin.py) | The claude-kaizen plugin's copies match the repo's, its manifests agree, and its setup hook builds the venv quietly |
| 🔠 [`test_markdown_title_case.py`](test_markdown_title_case.py) | Headings and opening bold labels use Title Case, in the paths its `CHECKED_PATHS` lists |
| ⏱️ [`test_claude_run_limits.py`](src/test_claude_run_limits.py) | Every scripted `claude -p` run in `src/` and `plugins/` sets a turn or time limit |
