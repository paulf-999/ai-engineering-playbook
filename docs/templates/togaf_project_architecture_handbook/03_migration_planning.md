# 🛤️ 3. Migration planning

**Purpose:** compare the ways to make the change, list what could go wrong, and lay out the steps from today to the target. (TOGAF: Phase E, Opportunities and Solutions, and Phase F, Migration Planning.)

[Back to the overview](README.md) · Previous: [2. Baseline and target architecture](02_baseline_and_target_architecture.md) · Next: [4. Implementation governance](04_implementation_governance.md)

## 📌 Summary

Fill this in once the sections below are done, listing up to three top risks. The executive summary copies these lines.

- 🧭 **Chosen option:** {{chosen_option}}, in {{number_of_steps}} steps by {{finish_date}}
- ⚠️ **Risk 1:** {{risk_1}}, reduced by {{mitigation_1}}
- ⚠️ **Risk 2:** {{risk_2}}, reduced by {{mitigation_2}}
- ⚠️ **Risk 3:** {{risk_3}}, reduced by {{mitigation_3}}

## 🧭 OPTIONS: Ways to make the change

(TOGAF: Opportunities and Solutions.) List the realistic options, including doing nothing, and say which was chosen and why.

| Option | Pros | Cons | Effort and cost | Chosen? |
|---|---|---|---|---|
| 🟰 Do nothing | {{pros}} | {{cons}} | {{cost}} | {{yes_or_no}} |
| 🅰️ {{option}} | {{pros}} | {{cons}} | {{cost}} | {{yes_or_no}} |

**Why this option:** {{reason}}

## ⚠️ RISKS_MIGRATION: Risks and migration plan

(TOGAF: Risk Management, and the transition steps of Migration Planning.) Name the risks and how to reduce each, then the steps in order. Aim for steps that each leave things working and can be rolled back.

| Risk | Likelihood | Impact | How we reduce it | Owner |
|---|---|---|---|---|
| ⚠️ {{risk}} | {{likelihood}} | {{impact}} | {{mitigation}} | {{owner}} |

The steps, in order:

| Order | Step | Owner | Depends on | Done when | Roll back by | Target date |
|---|---|---|---|---|---|---|
| 1️⃣ | {{transition_step}} | {{owner}} | {{dependency}} | {{done_when}} | {{rollback}} | {{date}} |

For a data move, "done when" is a good place to check that the new data matches the old, such as row counts and totals, before the old system is switched off.

<details>
<summary>How to rate likelihood and impact</summary>

Rate each as High, Medium or Low, and tackle risks rated High on both first.

| Rating | Likelihood | Impact |
|---|---|---|
| 🔴 High | Expected to happen | Stops the work or breaks something people rely on |
| 🟠 Medium | Could well happen | Delays the work or needs rework |
| 🟢 Low | Unlikely | A small, easily fixed setback |

</details>
