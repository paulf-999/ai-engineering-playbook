# 🧰 Using the handbook

**Purpose:** the steps to set up a project's copy of the handbook, which sections each page holds, and a note of what the project kept.

[Back to the overview](README.md)

## 🪜 1. How do I set up a project's copy?

1. Copy the handbook's folder into the project's own space, leaving the master copy as it is for the next project.
2. Answer the [questions to answer first](questions_to_answer_first.md).
3. Keep the sections that help, by their IDs from the table in section 2. For a small change, a few lines each in `SCOPE`, `VISION`, `STAKEHOLDERS`, `REQ_CONSTRAINTS`, `RISKS_MIGRATION` and `REVIEW_CHECKPOINTS` usually cover the essentials.
4. Keep every page, so links still work. Under each section you skip, replace its contents with "Not needed:" and the reason. Then fill in the tailoring note in section 3.
5. Replace the `{{placeholder}}`s, starting from your answers. Any left over show what's still to do. Fields only known during delivery, such as checkpoint outcomes, start as "Pending".
6. Write each page's summary, then build the executive summary from them. Share the pages with the owner and approver before work starts, and refresh the executive summary at each checkpoint.

With Claude, steps 1 to 4 can be one request, such as "copy the Project Architecture Handbook (TOGAF), here are my answers to its questions, keep the sections they need".

## 🏷️ 2. Which sections does each page hold?

Section IDs are the capitalised names at the start of some headings, such as `SCOPE`. Use them to say which sections a project keeps.

| Page | Section IDs | TOGAF phases |
|---|---|---|
| ❓ [Questions to answer first](questions_to_answer_first.md) | `QUESTIONS` | None |
| 🧭 [1. Architecture vision](01_architecture_vision.md) | `SCOPE`, `VISION`, `STAKEHOLDERS`, `PRINCIPLES` | Preliminary, A |
| 🔀 [2. Baseline and target architecture](02_baseline_and_target_architecture.md) | `BASELINE_TARGET` | B, C, D |
| 🛤️ [3. Migration planning](03_migration_planning.md) | `OPTIONS`, `RISKS_MIGRATION` | E, F |
| 🚦 [4. Implementation governance](04_implementation_governance.md) | `REVIEW_CHECKPOINTS`, `CHANGE_LOG` | G, H |
| 📋 [5. Requirements management](05_requirements_management.md) | `REQ_CONSTRAINTS` | Requirements Management |
| 📊 [Executive summary](00_executive_summary.md) | `EXEC_SUMMARY` | None |
| ✂️ Using the handbook (this page) | `TAILOR` | Preliminary |

## ✂️ 3. TAILOR: Which sections did this project keep?

(TOGAF: tailoring, in the Preliminary phase.) Fill this in so readers know what was skipped on purpose.

| Field | Value |
|---|---|
| ✅ Sections kept | {{sections_kept}} |
| 🚫 Sections marked "Not needed" | {{sections_not_needed}} |
| 💬 Why | {{reason}} |

## 📚 4. Where can I find TOGAF definitions?

For the formal meaning of a TOGAF term, see [The Open Group's definitions](https://www.opengroup.org/architecture/doc-review/protected-d3/htmlclean/chap03.html). They come from a 2008 public draft of TOGAF 9, so some wording is older than the current standard.
