# ADR 0007: PR Size Cap Lets Anyone Add the Exemption Label

- **Status:** accepted
- **Date:** 2026-12-12
- **Risk Level:** medium-risk

## 🧩 Problem

[ADR 0001](0001_pr_size_cap.md) let only a maintainer add the `oversized-pr` label, so a bulk change that had to land together waited on a maintainer. The label and the PR description already make each exemption visible to reviewers, so the maintainer step added delay without adding a check.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Anyone adds the `oversized-pr` label | A bulk change needn't wait for a maintainer, and the exemption still shows on the PR | Authors can exempt their own PRs, so reviewers must check the reason |
| ❌ Keep the label for maintainers only | A second person agrees to each exemption | A bulk change waits for a maintainer |

## ✅ Decision

- 📏 **Line Cap:** a PR changes at most 200 lines, checked by [`git_validate_num_line_changes.sh`](../../../../src/sh/git/git_validate_num_line_changes.sh) in the `pr_lines` job. 200 is the low end of SmartBear's 200–400 lines-per-review range.
- 📁 **File Cap:** a PR changes at most 20 files, checked by [`git_validate_num_file_changes.sh`](../../../../src/sh/git/git_validate_num_file_changes.sh) in the `pr_size` job.
- ⚙️ **Generated Files:** lock files, minified files and `vendor/` or `dist/` folders don't count, since tools write them; one list in [`_git_pr_size_utils.sh`](../../../../src/sh/git/_git_pr_size_utils.sh) serves both checks.
- 🏷️ **Only Exemption:** anyone who can label PRs on the repo, which GitHub limits to triage access or higher, adds the `oversized-pr` label for one bulk change that must land together, and the description says why.

## ⚖️ Consequences

- ➕ **Easier:** a bulk change lands without waiting for a maintainer, and the exemption still shows on the PR as a visible label.
- ➖ **Harder:** reviewers must check that each exemption's reason holds, since authors can label their own PRs.
- 🔁 **To Change It:** edit the 200 and 20 defaults in the two scripts, or the pattern list in `_git_pr_size_utils.sh`.
