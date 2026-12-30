# 📋 All Guardrails

**Purpose:** where to find each guardrail and how they were ranked, as the detail behind [AI Guardrails](../ai_guardrails.md).

The guardrails are on two pages, common practice first:

| Page | What it covers | Guardrails |
|---|---|---|
| 🌍 [Common Practice](_all_guardrails/_common_practice_guardrails.md) | Guardrails most teams would have, covering how AI-written code is tested, reviewed, secured and planned | 16 |
| 🏠 [Bespoke](_all_guardrails/_bespoke_guardrails.md) | Guardrails specific to this repo, such as limits on PR size and checks on Claude's plans | 19 |

Each page groups its guardrails by theme and ranks them, with the most needed first in each theme. Claude judged which are common practice, without a survey.

Each row links its source, and the [design guards](../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) describe the PR checks in detail. The commit hooks, listed in [`.pre-commit-config.yaml`](../../../../.pre-commit-config.yaml), aren't all shown. A test fails when a Claude hook is missing from these pages. They sit in `docs/`, so they're never installed with the Claude setup.

Three independent Claude readers set most of the MoSCoW ratings, as the middle of their three answers. The maintainer set the secret scan, AI code review and 110-line rule limit.
