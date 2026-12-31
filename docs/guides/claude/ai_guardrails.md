# 🛡️ AI Guardrails

**Purpose:** why a repo with AI-written code needs guardrails, which to add first, and how to add your own.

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

To put them in place:

- 📖 **Learn How:** the [Common Practice page](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) covers each one, plus 6 more for later.
- 📥 **Install the Claude Parts:** follow the [getting-started guide](../getting_started.md), which also adds some bespoke guardrails.
- 🛠️ **Set Up the Rest Yourself:** GitHub settings, CI/CD jobs and file owners.
- 👤 **Keep a Person Approving PRs:** guardrails have [known gaps](ai_guardrails/_known_gaps.md), such as Claude missing an instruction.

## 🏠 Then Add Bespoke Guardrails

Next, create guardrails for your own use cases, such as keeping PRs small enough to review. Here are examples I created for this repo:

| Theme | What this repo does | Your team's part |
|---|---|---|
| 📬 **Reviewable PRs** | Blocks PRs of over 20 files | Split big changes, and rate each PR's risk |
| 🗺️ **Clear Plans** | Sends back long plans with no why or what | Read each plan before approving it |
| 📣 **Safe Publishing** | Tells Claude to show you tickets and pages before posting | Read each draft before saying yes |

See [all 25 bespoke guardrails](ai_guardrails/_all_guardrails/_bespoke_guardrails.md).

### 🚦 How to Rate a PR's Risk

Rate the harm if the change broke after merge:

| Risk | When | What the PR needs |
|---|---|---|
| 🟢 **Low** | Nobody else relies on it | Nothing extra |
| 🟡 **Medium** | Others rely on it, but a revert undoes the harm | Think about writing a decision record |
| 🔴 **High** | Breaks others' work, or a revert won't undo the harm | A decision record, or a reason for not having one |

A [decision record](../../decisions/adr/README.md) notes what was decided and why, and the [PR template](../../../.github/pull_request_template.md) holds the full risk definitions.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 🌍 [Common practice guardrails](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) | The minimum every repo should have, then what to add as needs grow |
| 🏠 [Bespoke guardrails](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) | The guardrails specific to this repo, grouped by theme |
| 🙋 [AI PR standards](../../../.github/ai_pr_standards.md) | Six rules for PRs that use AI, such as naming a person who owns each one |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | What the guardrails are known to miss, and the changes to them that were turned down |
