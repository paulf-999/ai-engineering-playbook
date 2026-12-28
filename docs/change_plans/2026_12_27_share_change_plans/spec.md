# Spec: Share Change Plans

**Saved:** 2026-12-27 · **Approved By:** maintainer · **Edits after Plan:** 0

> 📐 **Spec:** This file sets out what a change to this repo includes, and what it leaves out.

- **Change:** `git-create-pr` commits a cleaned copy of a saved plan's three files to `docs/change_plans/<change>/`, and links them from the PR.
- **Files Changed:** the `git-create-pr` skill and its evals, the saved plans rule, the PR size checks, and the docs that describe them.
- **Why:** reviewers see the reasoning beside the change, and it's kept in git history.
- **Out of Scope:** changing the PR template, sharing plans from one-repo installs, and copying plans for past changes.
