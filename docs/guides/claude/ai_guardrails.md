# 🛡️ AI Guardrails

**Purpose:** why a repo with AI-written code needs guardrails, which to add first, and which extras to agree with your team.

## 🐢 The Problem

AI writes code faster than teams can review it:

- 📬 **PRs Pile Up:** a PR takes seconds to generate, but far longer to review.
- 👍 **Blind Approvals Creep In:** a quick "LGTM" lets issues reach `main` unnoticed.
- 🧟 **Nobody Understands the Code:** one-off code for nice-to-have features is hard to review, then hard to support.

## 🌍 Start with the Minimum

Every repo where AI writes code should have the same 8 guardrails, which cover five areas:

| Area | What happens | Guardrails |
|---|---|---|
| 🧪 **Tested** | A PR can't merge until the checks you choose pass, such as its tests | 1 |
| 👓 **Reviewed** | An AI review, which you run on each PR, looks for quality and security problems | 1 |
| 🔐 **Secure** | Each PR is scanned for leaked passwords, and its Python code for common mistakes, such as unsafe database queries. Other languages need their own checker | 2 |
| 🗺️ **Planned** | Claude is told to agree its plan with you before coding, and to ask before changing many files | 2 |
| 🗝️ **Access** | Claude is blocked from the usual ways of opening password files or force-deleting folders, and is told to ignore instructions hidden in web pages | 2 |

The [Common Practice page](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) lists all 8, and what to add next. One command, in the [getting-started guide](../getting_started.md), installs 5 of them, but it also brings some of the extras below, so agree those with your team before you run it.

## 🏠 Then Agree the Extras

The extras are this repo's own ideas, so your team may not have seen them before. Suggest these three first, because their benefit is easy to see:

| Guardrail | Problem it solves | What it asks of your team |
|---|---|---|
| 📦 **PR size limits** | Huge PRs get approved without being read | Split changes of over 20 files, which can't merge once GitHub requires the check, and expect a warning over 200 added and removed lines. A label on the PR allows exceptions |
| 🚥 **Risk level on each PR** | Reviewers can't tell which PRs need the most care | Tick one of three levels, explained below. A PR without one is flagged but can still merge |
| 📋 **Plans that say why and what** | You approve a plan without noticing it never gave a reason or a scope | Nothing extra: Claude is made to add whichever is missing from plans of 15 lines or more |

To add them, keep each copied file at the same path as in this repo:

- 📦 **PR Size Limits:** copy the `pr_size` and `pr_lines` jobs from [`pr_governance.yml`](../../../.github/workflows/pr_governance.yml), [`git_validate_num_file_changes.sh`](../../../src/sh/git/git_validate_num_file_changes.sh), [`git_validate_num_line_changes.sh`](../../../src/sh/git/git_validate_num_line_changes.sh), [`_git_pr_size_utils.sh`](../../../src/sh/git/_git_pr_size_utils.sh) and [`shell_utils.sh`](../../../src/sh/shell_utils.sh). Create a label named `oversized-pr` for exceptions.
- 🚥 **Risk Level:** copy the `risk_level` job from the same workflow, [`git_validate_risk_level.sh`](../../../src/sh/git/git_validate_risk_level.sh), `shell_utils.sh` and the Risk Level section of the [PR template](../../../.github/pull_request_template.md).
- 📋 **Plans:** nothing to copy, since this comes with the install command.

The [Bespoke page](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) lists all 19 extras.

## 🚦 How Risky Is the Change?

The more harm a change could do, the more thought it needs. So each PR says what harm it would do if it broke after merge. An ADR is an architecture decision record.

| Risk | When | Example | What the PR needs |
|---|---|---|---|
| 🟢 **Low** | Nobody else relies on it | A README typo fix | Nothing extra |
| 🟡 **Medium** | Others rely on it, but a revert fixes it | A new column | To consider an ADR |
| 🔴 **High** | Breaks others' work, or outlasts a revert | A renamed column | An ADR, or a reason for not having one |

The [PR template](../../../.github/pull_request_template.md) holds the full definitions.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 🌍 [Common practice guardrails](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) | The minimum every repo should have, then what to add as needs grow |
| 🏠 [Bespoke guardrails](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) | The guardrails specific to this repo, grouped by theme |
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | How the guardrails on those two pages were chosen and ranked |
| 🙋 [AI PR standards](../../../.github/ai_pr_standards.md) | Six rules for PRs that use AI, such as naming a person who owns each one |
| 📜 [Decision records](../../decisions/adr/README.md) | How to keep a record of why a high-risk change was made |
| 🚧 [Design guards](../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | The CI checks on each PR, and the GitHub settings that protect `main` |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, and the changes to them that were turned down |
