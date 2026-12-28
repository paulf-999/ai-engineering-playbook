# Share Change Plans

**Plan Status:** 🟢 Active · updated 2026-12-28
**Branch:** feature/share_change_plans

> 🗺️ **Plan:** This file lists the steps for making a change to this repo, and the check that proves each step worked.

See [intent.md](intent.md) and [spec.md](spec.md).

## Executive Summary

- **Outcome:** planned changes carry their reasoning into the repo and the PR.
- **Decisions Agreed:** commit all three files in one folder per change, and link to them rather than paste them.
- **Assumptions:** a `docs/change_plans/` folder is how a repo opts in, and the three files don't count towards the PR size limits.

## Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Teach `git-create-pr` to clean, check, commit and link the files. | The shared and unshared plan evals pass. | ✅ Done |
| 2 | Leave the three files out of the PR size limits. | Tests show only those files are exempt. | ✅ Done |
| 3 | Record the decision and explain the folder. | ADR 0008 and the folder's README exist. | ✅ Done |
| 4 | Run every check. | `make test` and `pre-commit run --all-files` pass. | ✅ Done |
