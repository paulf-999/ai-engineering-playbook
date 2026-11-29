# 🧭 1. Architecture vision

**Purpose:** agree what the work covers, why it matters, who owns it, who cares about it and the rules for deciding. (TOGAF: the Preliminary phase and Phase A, Architecture Vision.)

[Back to the overview](README.md) · Next: [2. Baseline and target architecture](02_baseline_and_target_architecture.md)

## 📌 Summary

These lines are written only here, and the executive summary copies them. Fill in "What changes", "Decision needed" and "Effort and cost" from your answers to the [questions to answer first](questions_to_answer_first.md). Fill in the rest once the sections below are done.

- 🔄 **What changes:** {{what_changes}}
- 💡 **Why:** {{why}}
- ✅ **Decision needed:** {{decision_needed}}, from {{decision_maker}} by {{decision_date}}
- 👤 **Owner:** {{owner}}
- 💰 **Effort and cost:** {{effort_and_cost}}

## 🔭 SCOPE: What the work covers

(TOGAF: the four scoping dimensions.) Set the boundaries, so everyone knows what's in and what's out.

| Dimension | Question it answers | Value |
|---|---|---|
| ↔️ Breadth | Which teams, systems or data sources does it touch? | {{breadth}} |
| ↕️ Depth | How much detail does this work go into? | {{depth}} |
| 📅 Time period | When does it start and finish? | {{time_period}} |
| 🧩 Layers | Which of business, data, applications and technology change? | {{layers}} |
| 🔗 Depends on | Which other teams or projects must deliver something first? | {{dependencies}} |
| 🚫 Out of scope | What is deliberately left out? | {{out_of_scope}} |

## 🎯 VISION: What success looks like

(TOGAF: Architecture Vision.) Say in a few lines why the work matters and how you'll know it worked.

| Field | Value |
|---|---|
| 😣 Problem today | {{problem_today}} |
| 🌅 Outcome after the change | {{outcome}} |
| 💰 Value to the business | {{business_value}} |
| 📏 Success measure | {{success_measure}} |
| 📍 Value today | {{value_today}} |
| 🎯 Target value, and by when | {{target_value}} by {{target_date}} |
| 👤 Who measures it | {{measured_by}} |

## 👥 STAKEHOLDERS: Who cares about it

(TOGAF: Stakeholder Management.) List the people and teams who are affected or have a say, and how closely to involve each. Name the owner, who runs the work, and the approver, who signs it off.

| Name or team | Role | What they care about | Involvement |
|---|---|---|---|
| 👤 {{owner}} | Owner | {{concern}} | Key player |
| ✍️ {{approver}} | Signs off | {{concern}} | Key player |
| 🗄️ {{data_owner}} | Owns the data affected | Access, privacy and quality | Key player |
| 👥 {{name_or_team}} | {{role}} | {{concern}} | {{involvement}} |

<details>
<summary>How to pick each person's involvement</summary>

Place each person or team by how much say they have (power) and how much the work affects them (interest).

| Involvement | Power | Interest | How to involve them |
|---|---|---|---|
| 🔑 Key player | High | High | Involve in decisions and reviews |
| 🤝 Keep satisfied | High | Low | Brief at milestones, and ask before big changes |
| 📣 Keep informed | Low | High | Share progress regularly |
| 👁️ Minimal effort | Low | Low | Tell them about changes that affect them |

</details>

## 📐 PRINCIPLES: Rules for deciding

(TOGAF: Architecture Principles.) State the few rules the team uses to settle choices, so decisions stay consistent.

| Name | Rule | Why | What it means in practice |
|---|---|---|---|
| 📌 {{name}} | {{statement}} | {{rationale}} | {{implications}} |

<details>
<summary>An example principle</summary>

| Name | Rule | Why | What it means in practice |
|---|---|---|---|
| 📌 Single source of truth | Each dataset has one owning system | Copies drift and give different answers | Other systems read from the owner, never keep their own copy |

</details>
