# 🏛️ Project Architecture Handbook (TOGAF)

**Purpose:** a reusable handbook based on TOGAF (The Open Group Architecture Framework), so every architecture change:

- 📋 **Starts from a proven checklist:** not a blank page.
- 📊 **Ends in a one-page decision:** for leaders to sign off.

**📊 For leaders:** the [executive summary](00_executive_summary.md) gives the whole project on one page.

## 📑 Contents

1. [Who it's for](#-1-who-its-for)
2. [Questions to answer first](#-2-questions-questions-to-answer-first)
3. [The flow and the pages](#️-3-the-flow-and-the-pages)
4. [How to use it](#-4-how-to-use-it)
5. [What this project kept](#️-5-tailor-what-this-project-kept)
6. [TOGAF terms](#-6-togaf-terms)

## 👥 1. Who it's for

A tool to aid anyone leading an architecture or migration project, with no TOGAF knowledge needed. It helps most when a change touches more than one system, team or data source. Use as much or as little of it as you like.

Others on the team don't need to use it themselves:

- 🧑‍💼 **Leaders:** can read the [executive summary](00_executive_summary.md), and stop there unless they want detail.
- 👥 **Stakeholders:** may be asked a few of the questions, or to look over the pages that affect them.
- 🛠️ **Delivery teams:** carry on with their usual tools, and pick up the plan where it helps.

## ❓ 2. QUESTIONS: Questions to answer first

Start here. A short answer to each question drafts the section it fills. If you don't know yet, note who will find out and by when. Phase letters in the comments refer to TOGAF's cycle, shown in section 3.

**🔄 2.1 The change:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 🔄 What is changing? | One sentence | {{answer}} | [Architecture vision summary](01_architecture_vision.md#-summary) | The headline of the architecture vision, TOGAF's short statement of the change (Phase A). |
| 💡 Why now, and how will you know it worked? | Two lines: the reason, then one measurable sign of success | {{answer}} | [`VISION`](01_architecture_vision.md#-vision-what-success-looks-like) | The business case and success measure, also part of the architecture vision. |
| 🕰️ How does it work today? | A short paragraph, or a few bullets | {{answer}} | [`BASELINE_TARGET`](02_baseline_and_target_architecture.md#-baseline_target-today-target-and-gap) | Relates to the baseline architecture, i.e. the current-state architecture (Phases B to D). |

**👥 2.2 People and decisions:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 👥 Which people and teams are affected or have a say, who owns the work and who signs it off? | A list of names or teams, each with their role | {{answer}} | [`STAKEHOLDERS`](01_architecture_vision.md#-stakeholders-who-cares-about-it) | Stakeholder management: who to involve, and how closely. |
| ✅ What decision do you need, from whom, by when? | One line: the decision, who makes it and the date | {{answer}} | [Architecture vision summary](01_architecture_vision.md#-summary) | The sign-off leaders give; it heads the executive summary. |
| 🔎 Who checks the work before and after it goes live? | A name or role for before go-live, and one for after | {{answer}} | [`REVIEW_CHECKPOINTS`](04_implementation_governance.md#-review_checkpoints-when-the-work-gets-checked) | Relates to implementation governance, the checks made during delivery (Phase G). |

**🔭 2.3 Scope and effort:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 🔭 Which systems, data and teams are in scope, and what's left out? | Two short lists: in scope, and left out | {{answer}} | [`SCOPE`](01_architecture_vision.md#-scope-what-the-work-covers) | The scope of the architecture work: its breadth, depth, time period and layers. |
| 💰 Roughly how much time and spend, and from which teams? | A rough estimate per team, plus any spend | {{answer}} | [Architecture vision summary](01_architecture_vision.md#-summary) | The resources the work needs, part of TOGAF's statement of architecture work. |

**🚧 2.4 Requirements and constraints:**

| Question | What to give | Your answer | Fills | Comments |
|---|---|---|---|---|
| 📋 What must the result do, including what it must keep doing? | A list of must-haves, one per line | {{answer}} | [`REQ_CONSTRAINTS`](05_requirements_management.md#-req_constraints-must-haves-and-limits) | Relates to requirements, which TOGAF manages throughout the cycle. |
| 🚧 What can't change, such as a deadline, budget or system that must keep running? | A list of fixed limits, one per line | {{answer}} | [`REQ_CONSTRAINTS`](05_requirements_management.md#-req_constraints-must-haves-and-limits) | Relates to constraints, the fixed limits the target architecture must respect. |

**⚠️ 2.5 Risks:**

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

## 🗺️ 3. The flow and the pages

TOGAF's step-by-step cycle (the Architecture Development Method, or ADM) runs in phases. This handbook groups them into five pages, worked through in order. Requirements are captured throughout, not at one point.

```mermaid
flowchart LR
  subgraph S1["1. Architecture vision"]
    P["Ground rules<br/>(Preliminary)"] --> A["Vision<br/>(A)"]
  end
  subgraph S2["2. Baseline and target architecture"]
    B["Business<br/>(B)"] --> C["Data and applications<br/>(C)"] --> D["Technology<br/>(D)"]
  end
  subgraph S3["3. Migration planning"]
    E["Options<br/>(E)"] --> F["Migration plan<br/>(F)"]
  end
  subgraph S4["4. Implementation governance"]
    G["Delivery checks<br/>(G)"] --> H["Change control<br/>(H)"]
  end
  A --> B
  D --> E
  F --> G
  H -. next change .-> A
  R(("5. Requirements management<br/>(throughout)"))
```

Each page lists its section IDs, the capitalised names in its headings, such as `SCOPE`, which you use to pick sections:

| Page | What you decide | Section IDs | TOGAF phases |
|---|---|---|---|
| 🧭 [1. Architecture vision](01_architecture_vision.md) | What the work covers, what success looks like, who cares and the rules for deciding | `SCOPE`, `VISION`, `STAKEHOLDERS`, `PRINCIPLES` | Preliminary, A |
| 🔀 [2. Baseline and target architecture](02_baseline_and_target_architecture.md) | How things work today, how they should work after, and the gap | `BASELINE_TARGET` | B, C, D |
| 🛤️ [3. Migration planning](03_migration_planning.md) | Which way to make the change, what could go wrong, and the steps from today to the target | `OPTIONS`, `RISKS_MIGRATION` | E, F |
| 🚦 [4. Implementation governance](04_implementation_governance.md) | When the work gets checked, and how later changes are recorded | `REVIEW_CHECKPOINTS`, `CHANGE_LOG` | G, H |
| 📋 [5. Requirements management](05_requirements_management.md) | What the work must do, and the limits on how it's done | `REQ_CONSTRAINTS` | Requirements Management |
| 📊 [Executive summary](00_executive_summary.md) | Nothing new: it sums up the pages above for leaders | `EXEC_SUMMARY` | None |

## 🧰 4. How to use it

1. Copy this folder into the project's own space, leaving the master copy as it is for the next project.
2. Answer the questions in section 2.
3. Keep the sections that help, by their IDs from the table in section 3. For a small change, a few lines each in `SCOPE`, `VISION`, `STAKEHOLDERS`, `REQ_CONSTRAINTS`, `RISKS_MIGRATION` and `REVIEW_CHECKPOINTS` usually cover the essentials.
4. Keep every page, so links still work. Under each section you skip, replace its contents with "Not needed:" and the reason. Then fill in the tailoring note in section 5.
5. Replace the `{{placeholder}}`s, starting from your answers. Any left over show what's still to do. Fields only known during delivery, such as checkpoint outcomes, start as "Pending".
6. Write each page's summary, then build the executive summary from them. Share the pages with the owner and approver before work starts, and refresh the executive summary at each checkpoint.

With Claude, steps 1 to 4 can be one request, such as "copy the Project Architecture Handbook (TOGAF), here are my answers to its questions, keep the sections they need".

## ✂️ 5. TAILOR: What this project kept

(TOGAF: tailoring, in the Preliminary phase.) Fill this in so readers know what was skipped on purpose.

| Field | Value |
|---|---|
| ✅ Sections kept | {{sections_kept}} |
| 🚫 Sections marked "Not needed" | {{sections_not_needed}} |
| 💬 Why | {{reason}} |

## 📚 6. TOGAF terms

For the formal meaning of a TOGAF term, see [The Open Group's definitions](https://www.opengroup.org/architecture/doc-review/protected-d3/htmlclean/chap03.html). They come from a 2008 public draft of TOGAF 9, so some wording is older than the current standard.
