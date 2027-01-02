# 🛡️ AI Guardrails

**Purpose:** why AI-written code needs guardrails, which to add first, and examples of adding your own, for any team setting them up.

Guardrails are the practical part of AI governance, which also covers who is accountable and which uses of AI are allowed.

## 🐢 The Problem

AI writes code faster than teams can review it, and it can do more than write code:

- 📬 **PRs Pile Up:** a PR takes seconds to generate, but far longer to review.
- 👍 **Blind Approvals Creep In:** a quick "LGTM" lets issues reach `main` unnoticed.
- 🧟 **Nobody Understands the Code:** code gets merged that nobody has really read, so nobody can support it later.
- 🤖 **AI Acts in Your Name:** it can run commands, open files and post messages as you.

## 🎯 The Four Controls That Matter Most

If you remember only four things from this guide, make it these. The first two are also in the minimum below, and the other two are habits for your team:

| Control | Why it matters most | How this repo does it |
|---|---|---|
| 🧪 **Tests before merge** | It stops breakage the tests cover, even when nobody reads the PR closely | **CI/CD job:** [`ci.yml`](../../../.github/workflows/ci.yml), which [GitHub branch rules](../../target_architecture/architecture/_budget_and_guards.md#-github-settings) require to pass |
| ⛔ **Limits on what Claude can do** | Claude can miss an instruction, but not a block, though [scripts and MCP servers can get round some](ai_guardrails/_known_gaps.md) | **Claude Code setting:** blocked list in [`settings.json`](../../../src/sh/claude_install_config/settings.json.j2) |
| 🚦 **A risk rating on each PR** | Reviewers' time goes to the changes that could do the most harm | **PR template:** [risk tick boxes](../../../.github/pull_request_template.md), which a **CI/CD job**, [`pr_governance.yml`](../../../.github/workflows/pr_governance.yml), checks but doesn't block on |
| 👤 **One named owner per PR** | When ownership is shared, often nobody acts | **Team standard:** [AI PR standards](../../../.github/ai_pr_standards.md), plus [`CODEOWNERS`](../../../.github/CODEOWNERS) to show who to ask about high-risk files |

- 🛑 **Test the Owner:** if the change goes wrong, could they quickly suspend the system it runs in, without a committee? If not, give them the access and authority to.

To set them up, see the minimum below for tests and limits, and [how to rate a PR's risk](#-how-to-rate-a-prs-risk).

## 🌍 Start with the Minimum

Every repo where AI writes code should have these 6 guardrails. They use standard tools and built-in features:

| Guardrail | Why it matters |
|---|---|
| 🗺️ **Agree the plan before the code** | A wrong idea is cheaper to fix in a plan than in code |
| 🚧 **Block merging until tests pass** | AI code can look right and still be broken |
| 🤖 **Have a second AI review each PR** | The AI that wrote the code shouldn't be its only judge |
| 🔐 **Scan each PR for secrets and unsafe code** | A quick read misses a leaked password or unsafe query |
| ⛔ **Block risky deletes and password reads** | One bad command can delete files or expose a login |
| 🕵️ **Treat web pages as untrusted** | A page can hide instructions meant for Claude |

To put them in place:

- 📖 **Learn How:** the [Common Practice page](ai_guardrails/_all_guardrails/_common_practice_guardrails.md) covers each one, plus 8 more for later.
- 📥 **Install the Claude Parts:** follow the [getting-started guide](../getting_started.md), which also adds some bespoke guardrails.
- 🛠️ **Set Up the Rest Yourself:** GitHub settings and CI/CD jobs.
- 👤 **Keep a Person Approving PRs:** guardrails have [known gaps](ai_guardrails/_known_gaps.md), such as Claude missing an instruction. Once a second person joins, [make GitHub require it](ai_guardrails/_all_guardrails/_common_practice_guardrails.md#-require-a-persons-approval).

## 🏠 Then Add Bespoke Guardrails

Next, create guardrails for your own use cases, such as keeping PRs small enough to review. Here are examples I created for this repo:

| Theme | What this repo does | Your team's part |
|---|---|---|
| 📬 **Reviewable PRs** | Blocks PRs that change [too many files](ai_guardrails/_all_guardrails/_bespoke_guardrails.md#-reviewable-prs), unless labelled `oversized-pr` | Split big changes, and rate each PR's risk |
| 🗺️ **Clear Plans** | Sends back long plans with no why or what | Read each plan before approving it |
| 📣 **Safe Publishing** | Tells Claude to show you tickets and pages before posting | Read each draft before saying yes |

See the [bespoke guardrails](ai_guardrails/_all_guardrails/_bespoke_guardrails.md) page for all 25.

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
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | What the guardrails are known to miss |
| 🏛️ [AI governance laws and standards](../../target_architecture/reference_material/further_reading/ai_governance.md) | The key points of six outside sources, such as the EU AI Act |
