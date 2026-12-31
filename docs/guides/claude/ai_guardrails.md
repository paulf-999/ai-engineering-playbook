# 🛡️ AI Guardrails

**Purpose:** why a repo with AI-written code needs guardrails, which to add first, and which bespoke ones to agree with your team.

Guardrails are the practical part of AI governance, which also covers who is accountable and which uses of AI are allowed.

## 🐢 The Problem

AI writes code faster than teams can review it, and it can do more than write code:

- 📬 **PRs Pile Up:** a PR takes seconds to generate, but far longer to review.
- 👍 **Blind Approvals Creep In:** a quick "LGTM" lets issues reach `main` unnoticed.
- 🧟 **Nobody Understands the Code:** code gets merged that nobody has really read, so nobody can support it later.
- 🤖 **AI Acts in Your Name:** it can run commands, open files and post messages as you.

## 🌍 Start with the Minimum

Every repo where AI writes code should have these 6 guardrails. They use standard tools and built-in features, so any team can set them up. The examples use Claude Code:

| Guardrail | Why it matters |
|---|---|
| 🗺️ **Agree the plan before the code** | A wrong idea is cheaper to fix in a plan than in code |
| 🚧 **Block merging until tests pass** | AI code can look right and still be broken |
| 🤖 **Have a second AI review each PR** | The AI that wrote the code shouldn't be its only judge |
| 🔐 **Scan each PR for secrets and unsafe code** | A quick read misses a leaked password or unsafe query |
| ⛔ **Block risky deletes and password reads** | One bad command can delete files or expose a login |
| 🕵️ **Treat web pages as untrusted** | A page can hide instructions meant for Claude |

The [Common Practice page](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) shows how each one is implemented, and 6 more to add when you need them. The [getting-started guide](../getting_started.md) installs this repo's Claude skills, instructions and blocked commands. You set up the GitHub settings, CI/CD jobs and file owners yourself.

## 🏠 Then Add Bespoke Guardrails

Some problems need more than GitHub and Claude Code offer as standard, so this repo runs its own scripts and instructions for them. Before you copy any into your repo, agree them with your team, since they change how people work:

| Theme | Problem it solves | What this repo does | What it asks of your team |
|---|---|---|---|
| 📬 **Reviewable PRs** | Huge PRs get approved without being read | • Blocks PRs of over 20 files<br>• Warns on PRs of over 200 changed lines<br>• Asks the author to rate each PR's risk | Split big changes, and tick Low, Medium or High on each PR |
| 🗺️ **Clear Plans and Right-Sized Code** | Claude builds the wrong thing, or far too much of it | • Sends back long plans that don't cover what will change and why<br>• Has a second AI check plans of 30 or more lines, if you install the [preferences](../../../src/claude/README.md#-preferences)<br>• Warns when rewritten code adds over twice the lines it removes | Read each plan before approving it |
| 📣 **Safe Publishing** | Claude posts something wrong or private under your name | • Tells Claude to show you PR reviews, Jira tickets and Confluence pages before posting them, though the [PR review preference](../../../src/claude/README.md#-preferences) posts reviews on Claude's own PRs unseen<br>• Checks PR reviews for passwords | Read each draft before saying yes, and any review posted unseen soon after |

The [Bespoke page](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) lists all 25 bespoke guardrails. They include two more themes: keeping Claude's setup small, and running it safely unattended.

### 🚦 How to Rate a PR's Risk

The risk rating under Reviewable PRs asks what harm the change would do if it broke after merge. Riskier changes may need a decision record, a short note of [what was decided and why](../../decisions/adr/README.md):

| Risk | When | Example | What the PR needs |
|---|---|---|---|
| 🟢 **Low** | Nobody else relies on it | A README typo fix | Nothing extra |
| 🟡 **Medium** | Others rely on it, but a revert undoes the harm | A new database column | Think about writing a decision record |
| 🔴 **High** | Breaks others' work, or a revert won't undo the harm | A renamed database column | A decision record, or a reason for not having one |

The [PR template](../../../.github/pull_request_template.md) holds the full risk definitions.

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
