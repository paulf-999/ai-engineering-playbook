# 0002: PR risk level

- **Status:** accepted
- **Date:** 2026-11-30
- **Risk level:** medium-risk

## 🧩 Context

PRs didn't say how much harm a failure could do, so a reviewer couldn't tell which needed closer checks. [#612](https://github.com/paulf-999/ai-engineering-playbook/pull/612) settled it.

## ✅ Decision

- 🚥 **One level:** every PR ticks exactly one of `low-risk`, `medium-risk` or `high-risk` in the [PR template](../../.github/pull_request_template.md)'s Risk Level section, picking the higher if in doubt.
- 🛂 **Checked:** [`git_validate_risk_level.sh`](../../src/sh/git/git_validate_risk_level.sh) fails a PR that ticks none or several, and only Dependabot's PRs skip it.
- ☑️ **Checkboxes:** they give the script a fixed pattern to match, and cost the author one click.
- 🔒 **Untrusted body:** the PR body reaches the script only through `env`, never written into a `run` line.

## ⚖️ Consequences

- ➕ **Easier:** reviewers see at a glance which PRs need the closest look.
- ➖ **Harder:** authors must judge harm up front, and a wrong tick isn't caught.
- 🔁 **To change it:** the levels live in one `ALLOWED_RISK_LEVELS` array, which must match the PR template and the [ADR field values](README.md).
