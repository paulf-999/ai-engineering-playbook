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

The Claude review asks for changes when a PR breaks a "must", and its status fails until each broken rule is fixed or declined with a reason.
