# ADR 0001: PR Size Cap

- **Status:** superseded by 0007
- **Date:** 2026-11-30
- **Risk Level:** medium-risk

## 🧩 Problem

A file cap alone let a PR touch few files but thousands of lines and still pass. The exemption was a `release/` branch prefix, which hid the decision to skip the limit in a branch name. [#611](https://github.com/paulf-999/ai-engineering-playbook/pull/611) and [#613](https://github.com/paulf-999/ai-engineering-playbook/pull/613) settled it.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Line and file caps, with an `oversized-pr` label as the exemption | Catches large PRs with few files, and an exemption shows on the PR | A large change must be split, or wait for a maintainer's label |
| ❌ Keep the file cap alone | Nothing to build | A PR with few files but thousands of lines still passes |
| ❌ Keep `release/` branches as the exemption | Needs no maintainer step | Hides the exemption in a branch name, and clashes with what a release branch normally means |

## ✅ Decision

- 📏 **Line Cap:** a PR changes at most 200 lines, checked by [`git_validate_num_line_changes.sh`](../../../../src/sh/git/git_validate_num_line_changes.sh) in the `pr_lines` job. 200 is the low end of SmartBear's 200–400 lines-per-review range.
- 📁 **File Cap:** a PR changes at most 20 files, checked by [`git_validate_num_file_changes.sh`](../../../../src/sh/git/git_validate_num_file_changes.sh) in the `pr_size` job.
- ⚙️ **Generated Files:** lock files, minified files and `vendor/` or `dist/` folders don't count, since tools write them; one list in [`_git_pr_size_utils.sh`](../../../../src/sh/git/_git_pr_size_utils.sh) serves both checks.
- 🏷️ **Only Exemption:** a maintainer adds the `oversized-pr` label for one bulk change that must land together, and the description says why.

## ⚖️ Consequences

- ➕ **Easier:** reviews stay small, and an exemption shows on the PR as a visible label.
- ➖ **Harder:** a large change must be split by logical area, which takes planning.
- 🔁 **To Change It:** edit the 200 and 20 defaults in the two scripts, or the pattern list in `_git_pr_size_utils.sh`.
