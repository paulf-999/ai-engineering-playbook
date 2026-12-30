# 🛡️ AI Guardrails

**Purpose:** how this repo keeps AI-written code easy to review and maintain.

## 🐢 The Problem

AI writes code faster than teams can review it:

- 📬 **PRs Pile Up:** a PR takes seconds to generate, but far longer to review.
- 👍 **Blind Approvals Creep In:** a quick "LGTM" lets issues reach `main` unnoticed.
- 🧟 **Nobody Understands the Code:** one-off code for nice-to-have features is hard to review, then hard to support.

## 🚦 How Risky Is the Change?

The more harm a change could do, the more thought it needs. So each PR says what harm it would do if it broke after merge. An ADR is an architecture decision record.

| Risk | When | Example | What the PR needs |
|---|---|---|---|
| 🟢 **Low** | Nobody else relies on it | A README typo fix | Nothing extra |
| 🟡 **Medium** | Others rely on it, but a revert fixes it | A new column | To consider an ADR |
| 🔴 **High** | Breaks others' work, or outlasts a revert | A renamed column | An ADR, or a reason for not having one |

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
| 📏 **[PR size cap](../../../.github/CONTRIBUTING.md#-pull-requests)** | Keep each PR reviewable, at up to [200 changed lines](../../../src/sh/git/git_validate_num_line_changes.sh) and [20 files](../../../src/sh/git/git_validate_num_file_changes.sh) | Huge PRs being rubber-stamped | Anyone can skip it with the `oversized-pr` label |
| 🧱 **[Over-engineering check](../../../src/sh/git/git_validate_pr_growth.sh)** | Flag a rewritten file that adds over twice the lines it removes | Bloated AI rewrites | Any stated reason passes it, size is only a rough signal, and new files aren't checked |

### 🤝 Process

Habits agreed for every review:

| Guardrail | Purpose | Prevents | The catch |
|---|---|---|---|
| 🙋 **[A named author](../../../.github/ai_pr_standards.md)** | Have a person own each PR | Changes nobody owns | Nothing checks it |
| 📋 **[Testing shown in the PR](../../../.github/pull_request_template.md)** | Make testing visible | Untested code being merged | It's self-reported |

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 🌍 [Common practice guardrails](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) | How AI-written code here is tested, secure, reviewed and planned, using guardrails most teams would have |
| 🏠 [Bespoke guardrails](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) | The guardrails specific to this repo, ranked by theme |
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | How the guardrails on those two pages were chosen and ranked |
| 🚧 [Design guards](../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | The CI checks on each PR, and the GitHub settings that protect `main` |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, and the changes to them that were turned down |
