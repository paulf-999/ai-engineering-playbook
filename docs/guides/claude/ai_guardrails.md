# 🛡️ AI Guardrails

**Purpose:** how this repo keeps AI-written code easy to review and maintain, and what still gets through.

## 🐢 The Problem

AI writes code faster than teams can review it:

- 📬 **PRs Pile Up:** a PR takes seconds to generate, but far longer to review.
- 👍 **Blind Approvals Creep In:** a quick "LGTM" lets issues reach `main` unnoticed.
- 🧟 **Nobody Understands the Code:** one-off code for nice-to-have features is hard to review, then hard to support.

## 🚦 How Risky Is the Change?

The more harm a change could do, the more thought it needs. So each PR says what harm it would do if it broke after merge:

| Risk | When | Example | What the PR needs |
|---|---|---|---|
| 🟢 **Low** | Nobody else relies on it | A README typo fix | Nothing extra |
| 🟡 **Medium** | Others rely on it, but a revert fully undoes the harm | A new column | To consider an architecture decision record (ADR) |
| 🔴 **High** | A revert won't fully undo it, or it breaks others' work | A renamed column | An ADR, or a reason for not having one |

The [PR template](../../../.github/pull_request_template.md) holds the full definitions.

## 🛡️ The Guardrails

There are three kinds, each shown with two examples. Of these six, only the 20-file limit can block a merge.

### 📁 Repo-Wide

Rules that live in the repo itself:

| Guardrail | Purpose | Prevents | The catch |
|---|---|---|---|
| 📝 **[PR template](../../../.github/pull_request_template.md)** | Give every review the same context | PRs that skip their testing or risk | Only the risk level is checked |
| 📜 **[ADRs with a risk level](../../decisions/adr/README.md)** | Keep a record of why | Decisions lost once the PR closes | More writing for each decision |

### ⚙️ CI Checks

Scripts that GitHub runs on every PR:

| Guardrail | Purpose | Prevents | The catch |
|---|---|---|---|
| 📏 **PR size cap** | Keep each PR reviewable, at up to [200 changed lines](../../../src/sh/git/git_validate_num_line_changes.sh) and [20 files](../../../src/sh/git/git_validate_num_file_changes.sh) | Huge PRs being rubber-stamped | Anyone can skip it with the `oversized-pr` label |
| 🧱 **[Over-engineering check](../../../src/sh/git/git_validate_pr_growth.sh)** | Flag a rewritten file that adds over twice the lines it removes | Bloated AI rewrites | Any stated reason passes it, size is only a rough signal, and new files aren't checked |

### 🤝 Process

Habits agreed for every review:

| Guardrail | Purpose | Prevents | The catch |
|---|---|---|---|
| 🙋 **[A named author](../../../.github/ai_pr_standards.md)** | Have a person, never an agent, answer for each PR | Changes nobody owns | Nothing checks it |
| 📋 **[Testing shown in the PR](../../../.github/pull_request_template.md)** | Make testing visible | Untested code being merged | The author fills it in, so read it critically |

## 🕳️ What Still Gets Through

- 🙋 **Unread PRs:** a PR can merge without a person reading it.
- 🚦 **Failed Checks:** a PR can merge while its 200-line, over-engineering or risk level check is failing.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | Each rated guardrail and how well it works, including those against leaked secrets, deleted folders and unapproved plans |
| 🔧 [Guardrails that need work](ai_guardrails/_needs_work.md) | The ones rated as needing a change, with a suggestion for each |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, in detail |
