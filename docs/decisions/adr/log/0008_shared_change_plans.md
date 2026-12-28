# ADR 0008: Change Plans Are Committed and Linked

- **Status:** superseded by 0009
- **Date:** 2026-12-27
- **Risk Level:** medium-risk

## 🧩 Problem

Approved plans stay in the author's own Claude config directory, so reviewers can't see why a change was made or check it against what was agreed. PRs used to paste the plan in, but [#679](https://github.com/paulf-999/ai-engineering-playbook/pull/679) stopped that until it was ready and added value. [Anthropic's playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) keeps these files in version control.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Commit the files, and link them from the PR | Versioned and reviewed with the change, and the template stays short | Private details could reach git history, so each file is cleaned and checked first |
| ❌ Paste the files into the PR | No new files | Long PRs, and the reasoning sits outside git |
| ❌ Keep plans private | Nothing to build or leak | Reviewers never see the reasoning |

## ✅ Decision

- 📁 **Files:** `git-create-pr` commits `1_intent.md`, `2_spec.md` and `3_plan.md`, numbered in reading order, to `docs/change_plans/<change>/`, when the change has a saved plan.
- 🔗 **In the PR:** one bullet links them, so the [template](../../../../.github/pull_request_template.md) doesn't change and [ADR 0003](0003_pr_template_lightweight.md) stands.
- 🔀 **Opt-In:** it happens only in a repo that has a `docs/change_plans/` folder.
- 📏 **Size Limits:** those three files don't count towards the limits in [ADR 0007](0007_pr_size_cap_open_label.md), so sharing a plan never forces a split.

## ⚖️ Consequences

- ➕ **Easier:** reviewers can check a change against what was agreed, and the reason outlives the PR.
- ➖ **Harder:** authors must check for private details, which are hard to remove from git history.
- 🔁 **To Change It:** delete `docs/change_plans/` to stop sharing in one repo, or supersede this ADR to stop everywhere.
