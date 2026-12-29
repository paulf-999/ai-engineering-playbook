# ADR 0012: Only Plan-First Changes Commit a Plan

- **Status:** accepted
- **Date:** 2026-12-29
- **Risk Level:** medium-risk

## 🧩 Problem

[ADR 0010](0010_decisions_folder.md) commits the plan of every change that has one. In the first ten PRs to do so, from [#695](https://github.com/paulf-999/ai-engineering-playbook/pull/695) to [#725](https://github.com/paulf-999/ai-engineering-playbook/pull/725), plan files made up 735 of 2,423 changed lines, about 30%. Most of that repeats the PR's own "Why", so reviewers read the same reasoning twice.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Commit a plan only when it merges before the build | Each change's reasoning sits in one place, and git holds only plans someone needs there | Someone must judge when a plan is needed, and other plans stay in the author's private folder |
| ❌ Keep committing every saved plan | No judgement needed, and every plan outlives its PR | Adds about 30% to those PRs, mostly repeats |
| ❌ Commit plans by risk level | A clear trigger, already on every PR | Still copies plans nobody needs to review |
| ❌ Commit no plans | Nothing to clean or check for secrets | A team can't review a plan line by line, or build from an agreed version |

## ✅ Decision

- 🧾 **Where the Why Goes:** the team's Jira ticket if it raises one per change, otherwise a GitHub issue if the change needs discussion or will be built later, otherwise the PR's "Why". With a ticket or issue, the PR's "Why" sums it up in a line and links it.
- 📝 **When a Plan Is Committed:** only when it needs line-by-line review, or a later Claude session will build from it. This is settled before the plan is approved.
- 🤝 **Plan PR:** a committed plan always merges first, in its own PR, holding only `1_intent.md`, `2_spec.md` and `3_plan.md`, marked `⏳ Approved, not built`.
- 🔨 **Build PR:** it branches from `main` after that, follows and links the merged files, and marks the plan `✅ Built`. The plan PR's author builds it, unless that PR names someone else, and stops if the plan no longer fits `main`.
- 📂 **Unchanged:** these parts of ADR 0010 still apply:
  - **Folders:** ADRs sit in `docs/decisions/adr/`, and plans in `docs/decisions/claude_change_plans/YYYY/MM/<change>/`, by the date in the change's folder name.
  - **Opt-In:** plans are committed only in a repo that has that plans folder.
  - **Size Limits:** the three plan files don't count towards the limits in [ADR 0007](0007_pr_size_cap_open_label.md).

This replaces ADR 0010 and [ADR 0011](0011_plan_first_prs.md). Plans already committed stay as dated records.

## ⚖️ Consequences

- ➕ **Easier:** most PRs hold only the change itself, and reviewers read its reasoning once.
- ➖ **Harder:** a one-PR change's spec and steps aren't shared, so its PR or ticket must explain it alone.
- 🔁 **To Change It:** supersede this ADR, and change when `git-create-pr` and the saved plans rule commit a plan.
