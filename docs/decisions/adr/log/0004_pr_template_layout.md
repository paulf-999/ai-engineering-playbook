# ADR 0004: PR Template Layout and Its Skill Fill

- **Status:** superseded by 0005
- **Date:** 2026-12-10
- **Risk Level:** medium-risk

## 🧩 Problem

[#645](https://github.com/paulf-999/ai-engineering-playbook/pull/645) trimmed the [PR template](../../../../.github/pull_request_template.md) and made Risk Level a checkbox, as Type already was. Nothing yet showed that the `git-create-pr` skill fills the new layout well on a real PR, so the layout wasn't settled.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Accept the #645 layout as the standard | Authors, the skill and CI checks share one fixed layout | Changing it later needs a new ADR |
| ❌ Keep iterating on the template | Room to fix gaps as they show up | Every change unsettles the skill, CI checks and open PRs |

## ✅ Decision

- 📐 **Layout:** the template keeps the #645 sections in this order: Summary, Why, optional Additional Details, Type, Testing, Risk Level and an ADR line.
- ☑️ **One Tick Each:** a PR ticks exactly one Type box and one Risk Level box.
- 🤖 **Skill Fill:** PR bodies drafted by `git-create-pr` are accepted as they are when they fill this layout.
- 🧪 **Evidence:** the dummy [#646](https://github.com/paulf-999/ai-engineering-playbook/pull/646) was opened with the skill and then closed without merging.
  - **Body:** no placeholder was left, one Type and one Risk Level box were ticked, and sections that didn't apply were dropped.
  - **Checks:** every CI check passed, including the risk level check.
  - **Review:** its [scored review](https://github.com/paulf-999/ai-engineering-playbook/pull/646#issuecomment-7582057725) gave 9.0/10 with no blocking or important findings.

## ⚖️ Consequences

- ➕ **Easier:** authors, reviewers and CI checks can rely on one stable layout.
- ➖ **Harder:** a PR with nothing to test still has to put a row in the Testing table, and #646 made one up.
- 🔁 **To Change It:** supersede this ADR with one that gives the new layout and the PR that tested it.
