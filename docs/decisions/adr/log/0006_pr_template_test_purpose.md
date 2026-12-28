# ADR 0006: PR Template States Each Test's Purpose

- **Status:** accepted
- **Date:** 2026-12-10
- **Risk Level:** medium-risk

## 🧩 Problem

[ADR 0005](0005_pr_template_nothing_to_test.md) accepted the [PR template](../../../../.github/pull_request_template.md) layout, but its Testing table said what was run and its result, not what each test proves. A reviewer couldn't tell what a passing row meant. The Risk Level question also sat in a Note callout that added clutter. [#653](https://github.com/paulf-999/ai-engineering-playbook/pull/653) changes both.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ A Purpose column first in the Testing table | Every row says what it proves, in plain words | A fifth column makes the table wider |
| ❌ The purpose inside the Test cell | Keeps four columns | Crowds a cell already holding a link and a command |
| ❌ One line above the table | Short | Doesn't say what each row proves |

## ✅ Decision

- 📐 **Layout:** the template keeps the ADR 0005 sections in this order: Summary, Why, optional Additional Details, Type, Testing, Risk Level and an ADR line.
- ☑️ **One Tick Each:** a PR ticks exactly one Type box and one Risk Level box.
- 🤖 **Skill Fill:** PR bodies drafted by `git-create-pr` are accepted as they are when they fill this layout.
- 🧪 **Nothing to Test:** a PR with no check to run deletes the Testing table and writes "Nothing to test:" and why.
- 🎯 **Purpose First:** each Testing row opens with a Purpose cell saying, in plain words that make sense without any context, what the test proves.
- 🚦 **Plain Risk Question:** the Risk Level section asks "If this change broke after merge, what harm would it do?" as a plain line, not a callout.
- 🔎 **Evidence:** [#653](https://github.com/paulf-999/ai-engineering-playbook/pull/653) fills in the new layout, and the first PR drafted from it after merge is its test.

## ⚖️ Consequences

- ➕ **Easier:** reviewers see what each test proves without reading the command.
- ➖ **Harder:** authors write one more short cell per test.
- 🔁 **To Change It:** supersede this ADR with one that gives the new layout and the PR that tested it.
