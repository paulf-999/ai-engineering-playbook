# 📋 All Guardrails

**Purpose:** where to find each guardrail and how they were ranked, as the detail behind [AI Guardrails](../ai_guardrails.md).

The guardrails are on two pages, common practice first:

| Page | What it covers | Guardrails |
|---|---|---|
| 🌍 [Common Practice](_all_guardrails/_common_practice_guardrails.md) | What any repo can set up with standard tools and built-in features, starting with the minimum | 10 |
| 🏠 [Bespoke](_all_guardrails/_bespoke_guardrails.md) | Guardrails specific to this repo, such as limits on PR size and checks on Claude's plans | 25 |

A guardrail is common practice if most teams would want it and could set it up without this repo's own files, which Claude judged without a survey. Bespoke is ranked by theme.

Each row links its source, and the [design guards](../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) describe the PR checks in detail. The commit hooks, listed in [`.pre-commit-config.yaml`](../../../../.pre-commit-config.yaml), aren't all shown. A test fails when a Claude hook is missing from these pages. They sit in `docs/`, so they're never installed with the Claude setup.

The Common Practice page lists the minimum first. The Bespoke page lists the most needed first in each theme. Most of that order comes from ratings by three independent Claude readers, using the middle of their three answers. The maintainer rated the 110-line limit.
