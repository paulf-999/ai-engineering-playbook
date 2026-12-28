# ADR 0003: PR Template Stays Lightweight

- **Status:** accepted
- **Date:** 2026-12-01
- **Risk Level:** medium-risk

## 🧩 Problem

The [PR template](../../../../.github/pull_request_template.md) grew to 138 lines, about 70 of them a hidden Claude: Plan skeleton that most PRs never use. Testing, which every PR fills in, sat behind the ADR section. Filling it in was becoming an overhead.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ❌ Keep everything inline | One file to read | Every author scrolls past detail most PRs never use |
| ✅ Move rarely used sections to linked files | Short template, with the detail one link away | One more file to keep in step |
| ❌ Cut sections outright | Shortest template | Loses the plan detail reviewers check against |

## ✅ Decision

- ⏱️ **Quick to Fill In:** the [PR template](../../../../.github/pull_request_template.md) stays short, with its sections in the order an author fills them in.
- 🔗 **Linked Detail:** optional or rarely used detail, such as the [Claude: Plan skeleton](https://github.com/paulf-999/ai-engineering-playbook/blob/3eac237/.github/pull_request_template_claude_plan.md), lives in a linked file, not the template.
- 🚪 **Earn Its Place:** a new section goes in only when most PRs need it, and its PR says why.

## ⚖️ Consequences

- ➕ **Easier:** PRs are quicker to write and to review.
- ➖ **Harder:** the linked file must stay in step with the template, and adding a section needs a reason.
- 🔁 **To Change It:** supersede this ADR with one that says what the template must now carry inline, and why.
