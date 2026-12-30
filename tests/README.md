# 🧪 Tests

**Purpose:** how the `tests/` folder is laid out, where a new test goes, and which tests earn their place.

## 📁 Layout

Tests follow these layout rules:

- 🪞 **Mirrored Paths:** a test sits at the same path as the file it checks, so tests for `src/sh/git/git_validate_num_file_changes.sh` live in `tests/src/sh/git/test_git_validate_num_file_changes.py`.
  - **Folder Indexes:** [`src/claude/`](src/claude/README.md), [`src/py/`](src/py/README.md) and [`src/sh/`](src/sh/README.md) each list their tests and what they check.
  - **Plugins:** [`plugins/claude-kaizen/test_claude_kaizen_plugin.py`](plugins/claude-kaizen/test_claude_kaizen_plugin.py) checks the claude-kaizen plugin's copies match the repo's, its manifests agree, and its setup hook builds the venv quietly.
- 🔠 **Repo-Wide:** [`test_markdown_title_case.py`](test_markdown_title_case.py) checks headings and opening bold labels use Title Case, in the paths its `CHECKED_PATHS` lists.
- ⏱️ **Run Limits:** [`src/test_claude_run_limits.py`](src/test_claude_run_limits.py) checks every scripted `claude -p` run in `src/` and `plugins/` sets a turn or time limit.
- 🤝 **Shared Helpers:** modules that start with `_`, such as `_paths.py`, hold code several tests share, and aren't tests themselves.
  - **Importable:** `pythonpath = ["tests"]` in `pyproject.toml` lets any test import them by name.
- 🏷️ **Naming:** each test file is `test_<what it checks>.py`, and a pre-commit hook enforces the prefix.

## ▶️ Running

- ▶️ **Running:** `make test` runs every test, in parallel across CPU cores.
- ⚠️ **Not in Pre-commit:** the hooks don't run tests, so `make test` is a separate part of [Done means](../CLAUDE.md).

## 🏷️ Which Tests to Keep

| Keep or delete | When | Examples |
|---|---|---|
| ✅ Keep | It protects a core promise of a hook or CI check, or a common path | Blocking a bad commit; main options, common edge cases, clear error messages |
| 🗑️ Delete | It's neither | A rare edge case, a cosmetic check |

- 🔴 **Core:** cover the happy path, each failure that blocks, and both sides of any limit, such as exactly at a cap and one over it.
- 🧱 **Shared Helpers:** test them once in `tests/src/sh/test_shell_utils.py`, and give each script that uses them one test that it calls them correctly.
- 🔀 **Variants:** test them in one function rather than near-duplicates, and choose how by what each example runs:
  - **A Function That Runs Instantly:** loop over the examples in one case with `assert_no_problems` from [`_problems.py`](_problems.py), which names every bad one.
  - **A Script or Hook:** use parametrised cases, which run in parallel.
- ➕ **New Examples:** add one only if it proves something the others don't.
- 🐛 **Bug Fixes:** add one regression test.
- 🍂 **Same PR:** a PR that changes a script updates its tests, deletes those for removed behaviour, keeps names describing what the code does now, and updates the folder's README row.

The [tests checklist](../maintenance/quality/quality_rubrics/_repo.md#-rules-and-tests-checklists) catches duplicates and layout-only tests at each regular review.
