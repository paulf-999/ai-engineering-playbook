# 📋 All Guardrails

**Purpose:** where to find each guardrail and how they were ranked, as the detail behind [AI Guardrails](../ai_guardrails.md).

The guardrails are on two pages, common practice first:

| Page | What it covers | Guardrails |
|---|---|---|
| 🌍 [Common Practice](_all_guardrails/_common_practice_guardrails.md) | What every repo should have at a minimum, then what to add as needs grow, and how to reuse each one | 16 |
| 🏠 [Bespoke](_all_guardrails/_bespoke_guardrails.md) | Guardrails specific to this repo, such as limits on PR size and checks on Claude's plans | 19 |

Common Practice runs from the minimum to specific situations, and Bespoke is ranked by theme. Claude judged which are common practice, without a survey.

Each row links its source, and the [design guards](../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) describe the PR checks in detail. The commit hooks, listed in [`.pre-commit-config.yaml`](../../../../.pre-commit-config.yaml), aren't all shown. A test fails when a Claude hook is missing from these pages. They sit in `docs/`, so they're never installed with the Claude setup.

Three independent Claude readers set most of the MoSCoW ratings (Must, Should, Could or Won't have) on the Bespoke page, as the middle of their three answers. The maintainer set the 110-line rule limit. The Common Practice page uses levels instead, starting with the minimum for every repo.
