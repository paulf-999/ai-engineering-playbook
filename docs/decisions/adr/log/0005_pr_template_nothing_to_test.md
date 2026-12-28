# ADR 0005: PR Template Allows Nothing to Test

- **Status:** superseded by 0006
- **Date:** 2026-12-10
- **Risk Level:** medium-risk

## 🧩 Problem

[ADR 0004](0004_pr_template_layout.md) accepted the [PR template](../../../../.github/pull_request_template.md) layout, but its Testing table had no way to say a PR has nothing to test. The dummy [#646](https://github.com/paulf-999/ai-engineering-playbook/pull/646) had to make up a test row to fill it.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ A "Nothing to test:" line in place of the table | Honest, and matches the existing "ADR not needed:" line | One more instruction in the placeholder |
| ❌ An N/A row in the table | Keeps the table in every PR | An empty row says less than a reason |
| ❌ Do nothing | No change | Authors keep inventing tests |

## ✅ Decision

- 📐 **Layout:** the template keeps the ADR 0004 sections in this order: Summary, Why, optional Additional Details, Type, Testing, Risk Level and an ADR line.
- ☑️ **One Tick Each:** a PR ticks exactly one Type box and one Risk Level box.
- 🤖 **Skill Fill:** PR bodies drafted by `git-create-pr` are accepted as they are when they fill this layout.
- 🧪 **Nothing to Test:** a PR with no check to run deletes the Testing table and writes "Nothing to test:" and why.
- 🔎 **Evidence:** [#646](https://github.com/paulf-999/ai-engineering-playbook/pull/646) shows the gap, and the layout is otherwise as ADR 0004 tested it. No PR has used the "Nothing to test:" line yet, so the first trivial PR that does is its test.

## ⚖️ Consequences

- ➕ **Easier:** trivial PRs fill the Testing section honestly, without a made-up row.
- ➖ **Harder:** reviewers must judge whether the "Nothing to test:" reason holds.
- 🔁 **To Change It:** supersede this ADR with one that gives the new layout and the PR that tested it.
