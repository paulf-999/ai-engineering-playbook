# 📋 All Guardrails

**Purpose:** where to find each guardrail's rating, what the ratings mean and how they were scored, as the detail behind [AI Guardrails](../ai_guardrails.md).

The guardrails are on two pages, common practice first:

| Page | What it covers | Guardrails |
|---|---|---|
| 🌍 [Common Practice](_all_guardrails/_common_practice_guardrails.md) | Guardrails most teams would have, starting with how AI-written code here is tested, secure, reviewed and planned | 16 |
| 🏠 [Bespoke](_all_guardrails/_bespoke_guardrails.md) | Guardrails specific to this repo, such as limits on PR size and checks on Claude's plans | 19 |

Each page opens with its main guardrails, ranked by theme and then by MoSCoW, and lists the rest below. Claude judged which are common practice, without a survey.

Session counts were taken between 2026-12-23 and 2026-12-29, so they're a snapshot.

Rows showing "–" have no score or verdict, and "Not counted" as their evidence, because those go stale for checks that run on GitHub. AI code review is unscored too. The [design guards](../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) describe those checks, and [`.pre-commit-config.yaml`](../../../../.pre-commit-config.yaml) lists the commit hooks, which aren't all shown here.

Each row links its source or the design guards, which hold the detail. A test fails when a hook is missing from these pages. They sit in `docs/`, so they're never installed with the Claude setup.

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

- 🤖 **Scorers:** three Claude Sonnet readers, not people, rate each scored guardrail, so treat the scores as a guide.
- 🙈 **Cold:** they get no session context and can't see earlier ratings.
- 🧮 **Median:** each rating is the middle of the three, with MoSCoW and verdicts ordered from best to worst as the key lists them.
- 🙋 **Maintainer's Ratings:** the maintainer set the MoSCoW rating for the secret scan, AI code review and rule size. Other unscored rows keep the readers' last MoSCoW rating.
- 🔄 **Re-Rating:** three new readers re-rate a row when its guardrail changes in a way that could move its score.
