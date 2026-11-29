# 🏛️ TOGAF project architecture handbook

**Purpose:** a reusable, TOGAF-based handbook, so every architecture change starts from a proven checklist, not a blank page, and ends in a one-page decision for leaders.

**Version:** 0.2.0

**📊 For leaders:** the [executive summary](00_exec_summary.md) gives the whole project on one page.

## 📑 Contents

1. [Who it's for](#-who-its-for)
2. [Questions to answer first](#-questions-questions-to-answer-first)
3. [The flow, and the pages](#️-the-flow)
4. [How to use it](#-how-to-use-it)
5. [What this project kept](#️-tailor-what-this-project-kept)
6. [TOGAF terms](#-togaf-terms)

## 👥 Who it's for

A tool to help whoever leads the architecture work on a project think a change through and share it, with no TOGAF (The Open Group Architecture Framework) knowledge needed. It helps most when a change touches more than one system, team or data source, and you can use as much or as little of it as you like.

Others on the team don't need to use it themselves:

- 🧑‍💼 **Leaders:** can read the [executive summary](00_exec_summary.md), and stop there unless they want detail.
- 👥 **Stakeholders:** may be asked a few of the questions, or to look over the pages that affect them.
- 🛠️ **Delivery teams:** carry on with their usual tools, and pick up the plan where it helps.

## ❓ QUESTIONS: Questions to answer first

A good place to start, after copying the handbook: a few questions, grouped by theme, that the lead can answer with stakeholders' help. Short answers are fine, since each one becomes the first draft of the section it fills. Write "not yet known", with who will find out and by when, rather than leave one blank.

### 🔄 The change

| Question | Your answer | Fills |
|---|---|---|
| 🔄 What is changing, in one sentence? | {{answer}} | [Set up summary](01_set_up.md#-summary) |
| 💡 Why now, and how will you know it worked? | {{answer}} | [`VISION`](01_set_up.md#-vision-what-success-looks-like) |
| 🕰️ How does it work today? | {{answer}} | [`BASELINE_TARGET`](02_current_and_target.md#-baseline_target-today-target-and-gap) |

### 👥 People and decisions

| Question | Your answer | Fills |
|---|---|---|
| 👥 Which people and teams are affected or have a say, who owns the work and who signs it off? | {{answer}} | [`STAKEHOLDERS`](01_set_up.md#-stakeholders-who-cares-about-it) |
| ✅ What decision do you need, from whom, by when? | {{answer}} | [Set up summary](01_set_up.md#-summary) |
| 🔎 Who checks the work before and after it goes live? | {{answer}} | [`REVIEW_CHECKPOINTS`](04_deliver_and_govern.md#-review_checkpoints-when-the-work-gets-checked) |

### 🔭 Scope and effort

| Question | Your answer | Fills |
|---|---|---|
| 🔭 Which systems, data and teams are in scope, and what's left out? | {{answer}} | [`SCOPE`](01_set_up.md#-scope-what-the-work-covers) |
| 💰 Roughly how much time and spend, and from which teams? | {{answer}} | [Set up summary](01_set_up.md#-summary) |

### 🚧 Requirements and constraints

| Question | Your answer | Fills |
|---|---|---|
| 📋 What must the result do, including what it must keep doing? | {{answer}} | [`REQ_CONSTRAINTS`](05_requirements.md#-req_constraints-must-haves-and-limits) |
| 🚧 What can't change, such as a deadline, budget or system that must keep running? | {{answer}} | [`REQ_CONSTRAINTS`](05_requirements.md#-req_constraints-must-haves-and-limits) |

### ⚠️ Risks

| Question | Your answer | Fills |
|---|---|---|
| ⚠️ What breaks, and for whom, if the change goes wrong? | {{answer}} | [`RISKS_MIGRATION`](03_plan_the_change.md#️-risks_migration-risks-and-migration-plan) |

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

## 🗺️ The flow

TOGAF's step-by-step cycle (the Architecture Development Method, or ADM) runs in phases. This handbook groups them into five pages, worked through in order. Requirements are captured throughout, not at one point.

```mermaid
flowchart LR
  subgraph S1["1. Set up"]
    P["Ground rules<br/>(Preliminary)"] --> A["Vision<br/>(A)"]
  end
  subgraph S2["2. Current and target"]
    B["Business<br/>(B)"] --> C["Data and applications<br/>(C)"] --> D["Technology<br/>(D)"]
  end
  subgraph S3["3. Plan the change"]
    E["Options<br/>(E)"] --> F["Migration plan<br/>(F)"]
  end
  subgraph S4["4. Deliver and govern"]
    G["Delivery checks<br/>(G)"] --> H["Change control<br/>(H)"]
  end
  A --> B
  D --> E
  F --> G
  H -. next change .-> A
  R(("5. Requirements<br/>(throughout)"))
```

| Page | What you decide | Section IDs | TOGAF phases |
|---|---|---|---|
| 🧭 [1. Set up](01_set_up.md) | What the work covers, what success looks like, who cares and the rules for deciding | `SCOPE`, `VISION`, `STAKEHOLDERS`, `PRINCIPLES` | Preliminary, A |
| 🔀 [2. Current and target](02_current_and_target.md) | How things work today, how they should work after, and the gap | `BASELINE_TARGET` | B, C, D |
| 🛤️ [3. Plan the change](03_plan_the_change.md) | Which way to make the change, what could go wrong, and the steps from today to the target | `OPTIONS`, `RISKS_MIGRATION` | E, F |
| 🚦 [4. Deliver and govern](04_deliver_and_govern.md) | When the work gets checked, and how later changes are recorded | `REVIEW_CHECKPOINTS`, `CHANGE_LOG` | G, H |
| 📋 [5. Requirements](05_requirements.md) | What the work must do, and the limits on how it's done | `REQ_CONSTRAINTS` | Requirements Management |
| 📊 [Executive summary](00_exec_summary.md) | Nothing new: it sums up the pages above for leaders | `EXEC_SUMMARY` | None |

## 🧰 How to use it

1. Copy this folder into the project's own space, leaving the master copy as it is for the next project.
2. Answer the questions above.
3. Keep the sections that help, by their IDs from the table above. For a small change, a few lines each in `SCOPE`, `VISION`, `STAKEHOLDERS`, `REQ_CONSTRAINTS`, `RISKS_MIGRATION` and `REVIEW_CHECKPOINTS` usually cover the essentials.
4. Keep every page, so links still work. Under each section you skip, replace its contents with "Not needed:" and the reason, then fill in the tailoring note below.
5. Replace the `{{placeholder}}`s, starting from your answers. Any left over show what's still to do. Fields only known during delivery, such as checkpoint outcomes, start as "Pending".
6. Write each page's summary, then the executive summary from those, and share the pages with the owner and approver before work starts. Refresh the executive summary at each checkpoint.

With Claude, steps 1 to 4 can be one request, such as "copy the TOGAF project architecture handbook, here are my answers to its questions, keep the sections they need".

## ✂️ TAILOR: What this project kept

(TOGAF: tailoring, in the Preliminary phase.) Worth keeping, so readers know what was skipped on purpose.

| Field | Value |
|---|---|
| ✅ Sections kept | {{sections_kept}} |
| 🚫 Sections marked "Not needed" | {{sections_not_needed}} |
| 💬 Why | {{reason}} |

## 📚 TOGAF terms

For the formal meaning of a TOGAF term, see [The Open Group's definitions](https://www.opengroup.org/architecture/doc-review/protected-d3/htmlclean/chap03.html), a public draft of TOGAF 9 from 2008, so some wording is older than the current standard.
