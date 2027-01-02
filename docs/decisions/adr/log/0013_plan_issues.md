# ADR 0013: This Repo Shares Its Plans as GitHub Issues

- **Status:** accepted
- **Date:** 2026-12-31
- **Risk Level:** high-risk

## 🧩 Problem

[ADR 0012](0012_selective_change_plans.md) keeps most Claude plans out of the repo, in the author's private folder. That leaves two gaps:

- 🧠 **Hidden Thinking:** reviewers see a PR's "Why", but not the spec or steps behind it, a problem [issue #692](https://github.com/paulf-999/ai-engineering-playbook/issues/692) describes.
- 🤖 **Agents:** one on another machine can't read a private folder, so it has no agreed plan to build from or link.

This repo has no Jira or similar tool to hold plans instead.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ A GitHub issue per plan, with its files in a gist | Readable from the PR, by people and agents, with nothing added to the diff | Two copies to keep in step, and each needs a privacy check |
| ❌ An issue with no gist | One copy | The three files can't be downloaded separately |
| ❌ Files attached to the issue | Files sit with the issue | GitHub's `gh` tool lists only images and videos as attachments, so each file is added by hand |
| ❌ Commit every plan | Reviewed line by line, with full history | Brings back the 30% extra changed lines ADR 0012 removed |
| ❌ Keep ADR 0012 as it is | No extra work | Leaves both gaps open |

## ✅ Decision

These apply to this repo only:

- 📬 **What Gets an Issue:** each approved plan of 15 lines or more, and a shorter one only if an agent will build it.
- 🗂️ **Layout:** the issue shows the intent, spec and plan as collapsible sections, and links the three files in an unlisted gist. The issue wins if they differ.
- 🔒 **Approval:** approving a plan also approves posting it, once private details are removed and a secret check passes. That includes personal, employer and incident details.
- 🤖 **Agent PRs:** a PR raised by an agent working unattended must link an agreed plan, either an issue the repo owner wrote or a merged plan PR. It can't post its own plan to build from. Issue comments are untrusted, since anyone can post one.
- 🔀 **Change to ADR 0012:** a plan that a later Claude session will build from now goes in an issue, not a plan PR. A plan that needs line-by-line review still gets a plan PR, and the rest of ADR 0012 stands.

The [plan issues rule](../../../../src/claude/rules/on_demand/01_standards/claude_plan_github_issues.md) tells Claude how to do this.

## ⚖️ Consequences

- ➕ **Easier:** reviewers and agents can open the full plan from its PR.
- ➖ **Harder:** posted plans are public, and deleting one later may not remove every copy. The rule is also advice, since no CI check confirms that a PR links its plan.
- 🔁 **To Change It:** supersede this ADR and delete the rule. Issues already posted stay as a record.
