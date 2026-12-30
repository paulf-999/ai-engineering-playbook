# 🛡️ AI Guardrails

**Purpose:** why a repo with AI-written code needs guardrails, which to add first, and which bespoke ones to agree with your team.

## 🐢 The Problem

AI writes code faster than teams can review it:

- 📬 **PRs Pile Up:** a PR takes seconds to generate, but far longer to review.
- 👍 **Blind Approvals Creep In:** a quick "LGTM" lets issues reach `main` unnoticed.
- 🧟 **Nobody Understands the Code:** code gets merged that nobody has really read, so nobody can support it later.

## 🌍 Start with the Minimum

Every repo where AI writes code should have these 7 guardrails. They use standard tools and built-in features, so any team can set them up. The examples use Claude Code:

| Area | Guardrails | What they do |
|---|---|---|
| 🧪 **Tested** | Block merging until checks pass | GitHub won't merge a PR until its tests pass |
| 👓 **Reviewed** | Get an AI review of each PR | Claude looks for bugs and security problems before you approve |
| 🔐 **Secure** | Scan each PR for secrets<br>Scan code for security mistakes | Automatic checks catch passwords and unsafe code |
| 🗺️ **Planned** | Agree a plan before coding | Claude can't edit files until you approve its plan |
| 🗝️ **Limited** | Block risky files and commands<br>Give Claude security instructions | Claude is kept away from password files, and told to ignore commands hidden in web pages |

The [Common Practice page](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) explains each one, and 3 more to add when you need them.

## 🏠 Then Add Bespoke Guardrails

Some problems need more than GitHub and Claude Code offer as standard, so this repo has its own scripts and instructions for them. Agree these with your team first, since they change how people work:

| Theme | Problem it solves | What this repo does | What it asks of your team |
|---|---|---|---|
| 📬 **Reviewable PRs** | Huge PRs get approved without being read | • Blocks PRs of over 20 files<br>• Warns on PRs of over 200 changed lines<br>• Asks each PR for a risk level | Split big changes, and tick Low, Medium or High on each PR |
| 🗺️ **Clear Plans and Right-Sized Code** | Claude builds the wrong thing, or far too much of it | • Sends back long plans that don't say why and what<br>• Has a second AI check those plans<br>• Warns when a rewrite adds far more than it removes | Read each plan before approving it |
| 📣 **Safe Publishing** | Claude posts something wrong or private under your name | • Tells Claude to show you PR reviews, Jira tickets and Confluence pages before posting them<br>• Checks PR reviews for passwords | Read each draft before saying yes |

The [Bespoke page](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) lists all 25, including two more themes: keeping Claude's setup small, and running it safely unattended.

## 🚦 How Risky Is the Change?

The more harm a change could do, the more thought it needs. So each PR says what harm it would do if it broke after merge.

| Risk | When | Example | What the PR needs |
|---|---|---|---|
| 🟢 **Low** | Nobody else relies on it | A README typo fix | Nothing extra |
| 🟡 **Medium** | Others rely on it, but a revert fixes it | A new column | Think about writing a decision record |
| 🔴 **High** | Breaks others' work, or outlasts a revert | A renamed column | A decision record, or a reason for not having one |

A [decision record](../../decisions/adr/README.md) is a short note of what was decided and why. The [PR template](../../../.github/pull_request_template.md) holds the full risk definitions.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 🌍 [Common practice guardrails](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) | What any repo can set up, starting with the minimum |
| 🏠 [Bespoke guardrails](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) | The guardrails specific to this repo, grouped by theme |
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | How the guardrails on those two pages were chosen and ranked |
| 🙋 [AI PR standards](../../../.github/ai_pr_standards.md) | Six rules for PRs that use AI, such as naming a person who owns each one |
| 📜 [Decision records](../../decisions/adr/README.md) | How to keep a record of why a high-risk change was made |
| 🚧 [Design guards](../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | The CI checks on each PR, and the GitHub settings that protect `main` |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, and the changes to them that were turned down |
