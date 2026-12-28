# 🤖 AI PR Standards

> [!NOTE]
> **Work in Progress:** these rules are on trial, so the review status and open-PR checks report but don't block a merge.

**Purpose:** six rules for pull requests (PRs) that use AI, grouped by stage.

They cover PRs only. For data and access, see the [security rule](../src/claude/rules/always_on/01_standards/security.md).

## ✍️ Before Opening a PR

- **1. Named Author:** a person, never an agent, should be the PR's author or assignee, though Dependabot's PRs need neither.
- **2. Unneeded Additions:** you should remove anything the AI added that the task didn't need.
- **3. Existing Tools:** you should prefer existing tools over custom AI-written code, and give the reason when a dependency file changes.

## 📬 Opening a PR

- **4. Pace:** agents shouldn't open PRs faster than reviewers can clear them, so only an author's six oldest PRs ready for review should merge, and newer ones wait until older ones merge. Drafts don't count, since they can't merge.
- **5. One Topic:** you must give the agent one topic per PR, and split what it produces.

## 👀 Reviewing a PR

- **6. Right Approver:** you shouldn't shop for an approval, or count an AI review as one.
  - **Solo Maintainer:** your own merge is the approval, and the AI review is only advice.

## ⚖️ How Strict Each Rule Is

- 🟡 **Should or Must:** a rule is a "should" until a required check covers some of it, and then becomes a "must".
- 🧾 **Evidence, Not Truth:** a check proves that evidence exists, such as a written reason, not that it's true or the author's own.
- 🚦 **Review Status:** `git-review-pr` sets `ai_pr_standards_review` on the commit it reviewed, which fails while a Must or Should finding is neither fixed nor declined with a reason.
  - **Advisory:** it blocks a merge only where repo settings require it.
  - **Limit:** anyone with write access could set it by hand.
- 📌 **Which Copy Applies:** `git-review-pr` judges a PR by the base branch's copy of this file, and CI runs the base branch's copy of the checks, so a PR can't relax the rules it's judged by.
