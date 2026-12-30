# 📋 All Guardrails

**Purpose:** where to find each guardrail's rating, what the ratings mean and how they were scored, as the detail behind [AI Guardrails](../ai_guardrails.md).

The ratings are on two pages, by where each guardrail acts:

| Page | What it rates | Guardrails |
|---|---|---|
| 💻 [While Claude Works](_all_guardrails/_while_claude_works.md) | Deny rules, hooks and rules that act during a session | 14 (rows 1 to 14) |
| 🧰 [Skills and Agents](_all_guardrails/_skills_and_agents.md) | Limits built into skills, agents and the nightly run | 8 (rows 15 to 22) |

Commit, CI and GitHub checks aren't rated. The [design guards](../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) describe the main ones, and [`.pre-commit-config.yaml`](../../../../.pre-commit-config.yaml) lists the commit hooks.

Each rating row links its source, which holds the detail. A test fails when a hook is missing from these pages. They sit in `docs/`, so they're never installed with the Claude setup.

## 🔑 Key

| Label | What it means |
|---|---|
| 💪 **Strength** | How firmly it acts: Enforced, Reminder, Reported or Advisory, as the [table below](#-how-firm-they-are) explains |
| 🔢 **Score** | How well it prevents its problem, out of 10, judged on its strength, its coverage and the evidence that it fired |
| 🎯 **MoSCoW** | How much the repo needs it: Must, Should, Could or Won't have |
| ⚖️ **Verdict** | **Keep** it, **Revise** it (change how it works), **Not Doing Enough** (too weak for its problem) or **Not Justified** (drop it) |

## 🚦 How Firm They Are

Every guardrail has one of four strengths:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | A long plan that a second Claude scores too low is sent back up to twice, then shown to you |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines fails a check, but can still merge |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to get your go-ahead before a big change |

## 🧪 How These Were Scored

- 🤖 **Scorers:** three Claude Sonnet readers, not people, rate each guardrail, so treat the scores as a guide.
- 🙈 **Cold:** they get no session context and can't see earlier ratings.
- 🧮 **Median:** each rating is the middle of the three, with MoSCoW and verdicts ordered from best to worst as the key lists them.
- 🔄 **Re-Rating:** three new readers re-rate a row when its guardrail changes in a way that could move its score.
