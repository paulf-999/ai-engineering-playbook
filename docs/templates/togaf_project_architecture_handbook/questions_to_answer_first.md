# ❓ Questions to answer first

**Purpose:** the questions to answer before opening the other pages. Each answer drafts the section it fills.

[Back to the overview](README.md) · Next: [1. Architecture vision](01_architecture_vision.md)

## ❓ QUESTIONS: Questions to answer first

Short answers are fine. If you don't know yet, note who will find out and by when. Phase letters in the comments refer to TOGAF's cycle, shown in the [overview](README.md#️-4-how-is-the-handbook-organised).

**🔄 1. The change:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 🔄 What is changing? | One sentence | {{answer}} | [Architecture vision summary](01_architecture_vision.md#-summary) | The headline of the architecture vision, TOGAF's short statement of the change (Phase A). |
| 💡 Why now, and how will you know it worked? | Two lines: the reason, then one measurable sign of success | {{answer}} | [`VISION`](01_architecture_vision.md#-vision-what-success-looks-like) | The business case and success measure, also part of the architecture vision. |
| 🕰️ How does it work today? | A short paragraph, or a few bullets | {{answer}} | [`BASELINE_TARGET`](02_baseline_and_target_architecture.md#-baseline_target-today-target-and-gap) | Relates to the baseline architecture, i.e. the current-state architecture (Phases B to D). |

**👥 2. People and decisions:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 👥 Which people and teams are affected or have a say, who owns the work and who signs it off? | A list of names or teams, each with their role | {{answer}} | [`STAKEHOLDERS`](01_architecture_vision.md#-stakeholders-who-cares-about-it) | Stakeholder management: who to involve, and how closely. |
| ✅ What decision do you need, from whom, by when? | One line: the decision, who makes it and the date | {{answer}} | [Architecture vision summary](01_architecture_vision.md#-summary) | The sign-off leaders give; it heads the executive summary. |
| 🔎 Who checks the work before and after it goes live? | A name or role for before go-live, and one for after | {{answer}} | [`REVIEW_CHECKPOINTS`](04_implementation_governance.md#-review_checkpoints-when-the-work-gets-checked) | Relates to implementation governance, the checks made during delivery (Phase G). |

**🔭 3. Scope and effort:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 🔭 Which systems, data and teams are in scope, and what's left out? | Two short lists: in scope, and left out | {{answer}} | [`SCOPE`](01_architecture_vision.md#-scope-what-the-work-covers) | The scope of the architecture work: its breadth, depth, time period and layers. |
| 💰 Roughly how much time and spend, and from which teams? | A rough estimate per team, plus any spend | {{answer}} | [Architecture vision summary](01_architecture_vision.md#-summary) | The resources the work needs, part of TOGAF's statement of architecture work. |

**🚧 4. Requirements and constraints:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 📋 What must the result do, including what it must keep doing? | A list of must-haves, one per line | {{answer}} | [`REQ_CONSTRAINTS`](05_requirements_management.md#-req_constraints-must-haves-and-limits) | Relates to requirements, which TOGAF manages throughout the cycle. |
| 🚧 What can't change, such as a deadline, budget or system that must keep running? | A list of fixed limits, one per line | {{answer}} | [`REQ_CONSTRAINTS`](05_requirements_management.md#-req_constraints-must-haves-and-limits) | Relates to constraints, the fixed limits the target architecture must respect. |

**⚠️ 5. Risks:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| ⚠️ What breaks, and for whom, if the change goes wrong? | Up to three risks, each with who it affects | {{answer}} | [`RISKS_MIGRATION`](03_migration_planning.md#️-risks_migration-risks-and-migration-plan) | Relates to risk management, which shapes the migration plan (Phase F). |

<details>
<summary>Example answers, for a pipeline scheduler upgrade</summary>

| Question | Theme | Example answer |
|---|---|---|
| 🔄 What is changing? | The change | Upgrading the pipeline scheduler to its next major version |
| 💡 Why now? | The change | The current version loses support next year; success is every pipeline running on time for a month |
| 🕰️ How does it work today? | The change | 120 pipelines run nightly on the old version, on one shared server |
| 👥 Who is affected? | People and decisions | Data engineering owns and builds it, analytics uses the data, the platform team hosts it; the head of data signs off |
| ✅ Decision needed? | People and decisions | Approve the upgrade plan and two weeks of platform team time, from the head of data, by month-end |
| 🔎 Who checks? | People and decisions | The platform lead before go-live; the analytics manager a month after |
| 🔭 In scope? | Scope and effort | All production pipelines and both environments; rewriting pipeline logic is left out |
| 💰 Time and spend? | Scope and effort | Six weeks of one data engineer, two weeks of platform team time, no new licences |
| 📋 Must do? | Requirements and constraints | Keep running every existing pipeline unchanged, and alert on failures within 15 minutes |
| 🚧 Can't change? | Requirements and constraints | The old scheduler keeps running until the switch-over; finish before the financial year-end |
| ⚠️ What breaks? | Risks | Finance's daily sales report, if overnight pipelines fail |

</details>
