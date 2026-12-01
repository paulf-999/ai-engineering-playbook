# 🌿 Git Branching Strategy

**Purpose:** which branches to use in this repo, and how to name them.

Every branch starts from `main` and merges back into it through a PR, and a [pre-commit hook](../../src/sh/git/git_validate_branch_name.sh) checks each branch name.

## 🌱 Branch Types

| Branch | Use it for |
|---|---|
| 🏠 `main` | The long-lived branch that every other branch merges into |
| ✨ `feature/` | New features |
| 🚑 `hotfix/` | Urgent fixes |

## 📝 Naming Rules

The part after the prefix follows these rules:

- 🔡 **Characters:** no hyphens, uppercase, spaces or special characters, as the examples below show.
- ❓ **Why:** such names are safe in shell commands, URLs and CI without quoting.
- 🧩 **Exact Pattern:** the `VALID_GIT_BRANCH_NAME` variable in the [hook script](../../src/sh/git/git_validate_branch_name.sh).
- 🤖 **Dependabot:** CI skips the check for Dependabot's PRs, because their `dependabot/...` names can't be changed.

## ✅ Examples

Each row shows a valid name and an invalid one that breaks a single rule:

| Valid | Invalid | Rule broken |
|---|---|---|
| 🔗 `feature/add_pr_template` | `feature/add-pr-template` | Hyphen |
| 🔠 `feature/add_pr_123` | `feature/Add_PR` | Uppercase |
| 🔲 `hotfix/fix_commitlint` | `hotfix/fix commitlint` | Space |
| 💲 `hotfix/fix_symbol` | `hotfix/fix$symbol` | Special character |
| 🏷️ `feature/reformat_all_sql_models` | `bugfix/fix_typo` | Unknown prefix |
