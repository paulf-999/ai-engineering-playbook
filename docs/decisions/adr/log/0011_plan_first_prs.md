# ADR 0011: Some Plans Merge Before the Build

- **Status:** superseded by 0012
- **Date:** 2026-12-28
- **Risk Level:** medium-risk

## 🧩 Problem

[ADR 0010](0010_decisions_folder.md) keeps change plans in the repo, but `git-create-pr` commits each one with the finished code. By then it's too late for a teammate to shape the approach, and nobody else can build from a plan that sits in its author's private folder.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Two PRs, plan first, only when others need the plan early | Teammates agree the approach before code exists, and any session can build from `main` | Someone must judge when it applies, and a merged plan can go stale |
| ❌ Two PRs for every planned change | One rule, with no judgement | Doubles the reviews, even where the approach is clear |
| ❌ Keep one PR for everything | Nothing to change | Plans still arrive too late to shape |
| ❌ Track each build in a GitHub issue | A visible owner and queue | One more thing to create and keep in step for each change |

## ✅ Decision

- 🤝 **When:** use two PRs when a teammate should agree the approach first, or the build runs out of hours. This is settled before the plan is approved, and every other change keeps one PR.
- 📝 **Plan PR:** it holds only the three plan files, with `3_plan.md` marked `⏳ Approved, not built`.
- 🔨 **Build PR:** it branches from `main` after the plan merges, follows the merged files rather than a private copy, links them and marks the plan `✅ Built`.
- 🙋 **Owner:** the plan PR's author builds it, unless that PR names someone else.
- 🍂 **Stale Plans:** the build stops if the plan no longer fits `main`.

This adds to ADR 0010, whose folder, file names and opt-in still apply.

## ⚖️ Consequences

- ➕ **Easier:** teammates can change the approach while that's cheap, and anyone can pick up a build.
- ➖ **Harder:** a plan-first change waits for two reviews, and unbuilt plans are found only by their status line.
- 🔁 **To Change It:** supersede this ADR, and remove the two-PR steps from `git-create-pr` and the saved plans rule.
