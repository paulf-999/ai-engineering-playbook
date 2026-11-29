# 🏛️ TOGAF project template

**Purpose:** a master architecture doc for one project, cloned per project with only the sections it needs. It draws on TOGAF, The Open Group's enterprise architecture framework.

**Version:** 0.1.1

TOGAF terms follow [The Open Group's definitions](https://www.opengroup.org/architecture/doc-review/protected-d3/htmlclean/chap03.html), from an older public draft of TOGAF 9.

## 🧭 How to use it

1. Clone the template into the project's folder. Never edit the master copy.
2. Pick the sections by ID, for example: "clone the TOGAF template, keep SCOPE, STAKEHOLDERS, REQ_CONSTRAINTS and BASELINE_TARGET".
3. Delete the sections you didn't pick, and fill in the TAILOR note with what was kept and why.
4. Replace every `{{placeholder}}`. A placeholder left behind means the doc isn't finished.
5. Get the doc reviewed by its main stakeholders before work starts.

With Claude, steps 1 to 3 can be a single request that names the template and the section IDs.

## ✂️ TAILOR: Tailoring note

**TOGAF source:** Preliminary phase (tailoring). Always kept.

Record which sections this project uses, and why.

| Field | Value |
|---|---|
| ✅ Sections used | {{sections_used}} |
| 🚫 Sections omitted | {{sections_omitted}} |
| 💬 Reason | {{reason}} |

## 🔭 SCOPE: Context and scope

**TOGAF source:** the four scoping dimensions.

Set the boundaries of the work.

| Dimension | Value |
|---|---|
| ↔️ Breadth | {{breadth}} |
| ↕️ Depth | {{depth}} |
| 📅 Time period | {{time_period}} |
| 🧩 Domains | {{domains}} (Business, Data, Application, Technology) |

## 👥 STAKEHOLDERS: Stakeholders

**TOGAF source:** Stakeholder Management, using the power/interest grid.

List who has a stake in the work, and which power/interest group each falls in.

| Name | Role | Concern | Group |
|---|---|---|---|
| 👤 {{name}} | {{role}} | {{concern}} | {{group}} |

The power/interest grid sets each stakeholder's group:

| Group | Power | Interest |
|---|---|---|
| 🔑 Key Players | High | High |
| 🤝 Keep Satisfied | High | Low |
| 📣 Keep Informed | Low | High |
| 👁️ Minimal Effort | Low | Low |

## 📋 REQ_CONSTRAINTS: Requirements and constraints

**TOGAF source:** Requirements Management, and constraints.

Separate what the work must do from the limits on how it's done.

- 🎯 **Requirements (the what):**
  - {{requirement}}
- 🚧 **Constraints (limits on the how):**
  - {{constraint}}

## 🔀 BASELINE_TARGET: Baseline, target and gap analysis

**TOGAF source:** Phases B to D, and the Architecture Definition Document.

Compare the current state with the target in each domain, and name the gap.

| Domain | Baseline | Target | Gap |
|---|---|---|---|
| 🏢 Business | {{baseline}} | {{target}} | {{gap}} |
| 🗄️ Data | {{baseline}} | {{target}} | {{gap}} |
| 🖥️ Application | {{baseline}} | {{target}} | {{gap}} |
| ⚙️ Technology | {{baseline}} | {{target}} | {{gap}} |

## 📐 PRINCIPLES: Principles

**TOGAF source:** Architecture Principles.

State the principles that guide decisions on this work.

| Name | Statement | Rationale | Implications |
|---|---|---|---|
| 📌 {{name}} | {{statement}} | {{rationale}} | {{implications}} |

## ⚠️ RISKS_MIGRATION: Risks and migration plan

**TOGAF source:** Risk Management, and Phases E and F.

List the risks with their mitigations, then the steps from the current state to the target, in order.

| Risk | Mitigation |
|---|---|
| ⚠️ {{risk}} | {{mitigation}} |

| Order | Transition step |
|---|---|
| 1️⃣ {{order}} | {{transition_step}} |
