# 📋 5. Requirements management

**Purpose:** keep one list of what the work must do and the limits on how it's done, added to at every stage. (TOGAF: Requirements Management, at the centre of the cycle.)

[Back to the overview](README.md) · Previous: [4. Implementation governance](04_implementation_governance.md)

## 📌 Summary

Keep this up to date as requirements are added or changed.

- 🎯 **Must-haves met:** {{number_met}} of {{number_of_must_haves}}
- 🚧 **Hardest limit:** {{hardest_constraint}}
- ❓ **Still open:** {{open_requirements}}

## 📋 REQ_CONSTRAINTS: Must-haves and limits

(TOGAF: requirements and constraints.) A requirement is something the result must do, including what it must keep doing. A constraint is a limit on how the work is done. Keep them apart, since they're checked differently.

- 🏷️ **Priority:** Must, Should or Could.
- 🚥 **Status:** Open, Agreed or Met.

| ID | Requirement | Priority | Asked for by | How we check it | Status |
|---|---|---|---|---|---|
| 🎯 R1 | {{requirement}} | {{priority}} | {{source}} | {{check}} | {{status}} |

| ID | Constraint | Why it applies | Can it change? | How we check it |
|---|---|---|---|---|
| 🚧 C1 | {{constraint}} | {{reason}} | {{negotiable}} | {{check}} |

### 🗄️ Data checks

For a change that moves or reshapes data, answer each check and add a requirement or constraint where it applies. Write "Not needed:" and the reason where one doesn't apply.

| Check | Question | Answer |
|---|---|---|
| 🧮 Data matches | How will you prove the new data matches the old? | {{answer}} |
| ✅ Quality | Which quality rules must still hold, such as no missing keys? | {{answer}} |
| 🔐 Access and privacy | Who may see the data, and does it hold personal or sensitive fields? | {{answer}} |
| 🗃️ Retention and regulation | How long must it be kept, and which regulations apply? | {{answer}} |
| 📊 Downstream users | Which reports, dashboards or teams read it, and who tells them? | {{answer}} |
