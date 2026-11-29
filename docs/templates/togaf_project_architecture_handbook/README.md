# 🏛️ Project Architecture Handbook (TOGAF)

**Purpose:** a reusable handbook based on TOGAF (The Open Group Architecture Framework), so every architecture change:

- 📋 **Starts from a proven checklist:** not a blank page.
- 📊 **Ends in a one-page decision:** for leaders to sign off.

**📊 For leaders:** the [executive summary](00_executive_summary.md) gives the whole project on one page.

## 📑 Contents

1. [Why use this handbook?](#-1-why-use-this-handbook)
2. [Who is this handbook for?](#-2-who-is-this-handbook-for)
3. [Where do I start?](#-3-where-do-i-start)
4. [How is the handbook organised?](#️-4-how-is-the-handbook-organised)
5. [How do I use the handbook?](#-5-how-do-i-use-the-handbook)
6. [Which sections did this project keep?](#️-6-tailor-which-sections-did-this-project-keep)
7. [Where can I find TOGAF definitions?](#-7-where-can-i-find-togaf-definitions)

## 🎯 1. Why use this handbook?

Architecture and migration projects often start from a blank page. They usually begin with a request and little context. Constraints, stakeholders and risks then only become visible partway through, and what's learnt often stays in one person's head. This handbook brings it out early and writes it down:

- 🔍 **Context from day one:** the starting questions turn a bare request into scope, stakeholders, goals and constraints, so none are discovered mid-way.
- 📚 **Shared knowledge:** answers, decisions and the reasons behind them live in one place the whole team can read, including people who join later.
- 🧭 **Nothing important missed:** options, risks, rollback, data checks and handover are all prompted.
- 📊 **A one-page decision:** leaders get a short summary of what's needed from them.
- 🏛️ **A recognised standard:** it follows TOGAF, the widely used enterprise architecture framework, so the approach carries weight.

## 👥 2. Who is this handbook for?

A tool to aid anyone leading an architecture or migration project, with no TOGAF knowledge needed. It helps most when a change touches more than one system, team or data source. Use as much or as little of it as you like.

Others on the team don't need to use it themselves:

- 🧑‍💼 **Leaders:** can read the [executive summary](00_executive_summary.md), and stop there unless they want detail.
- 👥 **Stakeholders:** may be asked a few of the questions, or to look over the pages that affect them.
- 🛠️ **Delivery teams:** carry on with their usual tools, and pick up the plan where it helps.

## ❓ 3. Where do I start?

Start with the [questions to answer first](questions_to_answer_first.md), grouped in five themes. Their answers draft the other pages.

## 🗺️ 4. How is the handbook organised?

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
| ❓ [Questions to answer first](questions_to_answer_first.md) | The answers that draft the other pages | `QUESTIONS` | None |
| 🧭 [1. Architecture vision](01_architecture_vision.md) | What the work covers, what success looks like, who cares and the rules for deciding | `SCOPE`, `VISION`, `STAKEHOLDERS`, `PRINCIPLES` | Preliminary, A |
| 🔀 [2. Baseline and target architecture](02_baseline_and_target_architecture.md) | How things work today, how they should work after, and the gap | `BASELINE_TARGET` | B, C, D |
| 🛤️ [3. Migration planning](03_migration_planning.md) | Which way to make the change, what could go wrong, and the steps from today to the target | `OPTIONS`, `RISKS_MIGRATION` | E, F |
| 🚦 [4. Implementation governance](04_implementation_governance.md) | When the work gets checked, and how later changes are recorded | `REVIEW_CHECKPOINTS`, `CHANGE_LOG` | G, H |
| 📋 [5. Requirements management](05_requirements_management.md) | What the work must do, and the limits on how it's done | `REQ_CONSTRAINTS` | Requirements Management |
| 📊 [Executive summary](00_executive_summary.md) | Nothing new: it sums up the pages above for leaders | `EXEC_SUMMARY` | None |

## 🧰 5. How do I use the handbook?

1. Copy this folder into the project's own space, leaving the master copy as it is for the next project.
2. Answer the [questions to answer first](questions_to_answer_first.md).
3. Keep the sections that help, by their IDs from the table in section 4. For a small change, a few lines each in `SCOPE`, `VISION`, `STAKEHOLDERS`, `REQ_CONSTRAINTS`, `RISKS_MIGRATION` and `REVIEW_CHECKPOINTS` usually cover the essentials.
4. Keep every page, so links still work. Under each section you skip, replace its contents with "Not needed:" and the reason. Then fill in the tailoring note in section 6.
5. Replace the `{{placeholder}}`s, starting from your answers. Any left over show what's still to do. Fields only known during delivery, such as checkpoint outcomes, start as "Pending".
6. Write each page's summary, then build the executive summary from them. Share the pages with the owner and approver before work starts, and refresh the executive summary at each checkpoint.

With Claude, steps 1 to 4 can be one request, such as "copy the Project Architecture Handbook (TOGAF), here are my answers to its questions, keep the sections they need".

## ✂️ 6. TAILOR: Which sections did this project keep?

(TOGAF: tailoring, in the Preliminary phase.) Fill this in so readers know what was skipped on purpose.

| Field | Value |
|---|---|
| ✅ Sections kept | {{sections_kept}} |
| 🚫 Sections marked "Not needed" | {{sections_not_needed}} |
| 💬 Why | {{reason}} |

## 📚 7. Where can I find TOGAF definitions?

For the formal meaning of a TOGAF term, see [The Open Group's definitions](https://www.opengroup.org/architecture/doc-review/protected-d3/htmlclean/chap03.html). They come from a 2008 public draft of TOGAF 9, so some wording is older than the current standard.
