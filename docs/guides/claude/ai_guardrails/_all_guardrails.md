# 📋 All Guardrails

**Purpose:** where to find each guardrail and what its labels mean, as the detail behind [AI Guardrails](../ai_guardrails.md).

The guardrails are on two pages, common practice first:

| Page | What it covers | Guardrails |
|---|---|---|
| 🌍 [Common Practice](_all_guardrails/_common_practice_guardrails.md) | Guardrails most teams would have, covering how AI-written code is tested, reviewed, secured and planned | 16 |
| 🏠 [Bespoke](_all_guardrails/_bespoke_guardrails.md) | Guardrails specific to this repo, such as limits on PR size and checks on Claude's plans | 19 |

Each page groups its guardrails by theme and ranks them, with the most needed first in each theme. Claude judged which are common practice, without a survey.

Each row links its source, and the [design guards](../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) describe the PR checks in detail. The commit hooks, listed in [`.pre-commit-config.yaml`](../../../../.pre-commit-config.yaml), aren't all shown. A test fails when a Claude hook is missing from these pages. They sit in `docs/`, so they're never installed with the Claude setup.

## 🔑 Key

| Label | What it means |
|---|---|
| 💪 **Strength** | How firmly it acts: Enforced, Reminder, Reported or Advisory, as the [table below](#-how-firm-they-are) explains |
| 🎯 **MoSCoW** | How much the repo needs it: Must, Should, Could or Won't have |

Three independent Claude readers set most of the MoSCoW ratings, as the middle of their three answers. The maintainer set the secret scan, AI code review and 110-line rule limit.

## 🚦 How Firm They Are

Every guardrail has one of four strengths:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | A long plan that a second Claude scores too low is sent back up to twice, then shown to you |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines fails a check, but can still merge |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to get your go-ahead before a big change |
