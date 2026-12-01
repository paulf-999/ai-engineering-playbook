# 🚦 4. Implementation governance

**Purpose:** a light checklist of when the work gets checked, from approving the plan to after go-live, and a log of changes made after approval. (TOGAF: Phase G, Implementation Governance, and Phase H, Architecture Change Management.)

[Back to the overview](README.md) · Previous: [3. Migration planning](03_migration_planning.md) · Next: [5. Requirements management](05_requirements_management.md)

## 📌 Summary

Keep this up to date while the work runs. Status is On track, At risk or Off track.

- 🚥 **Status:** {{status}}
- 📅 **Next checkpoint:** {{next_checkpoint}}
- 📝 **Changes since the plan was approved:** {{number_of_changes}}

## 🚦 REVIEW_CHECKPOINTS: When the work gets checked

(TOGAF: Implementation Governance.) Agree the points where someone checks that what's being built still matches the target and the principles. Keep, rename or drop the suggested checkpoints.

| Checkpoint | When | Who reviews | What they check | Outcome and date |
|---|---|---|---|---|
| ✍️ Plan approval | Before work starts | {{approver}} | The pages are complete and the option is the right one | Pending |
| 📐 Design review | Before building starts | {{reviewer}} | The design meets the target and principles | Pending |
| 🧪 Ready to go live | Before go-live | {{reviewer}}, {{data_owner}} | Tests pass, the data matches the old system, access and privacy are signed off, and rollback is ready | Pending |
| 🤝 Handover accepted | Before go-live | {{run_owner}} | Support, monitoring, failure handling, user training and retiring the old system each have an owner | Pending |
| 🔎 After go-live | {{weeks}} weeks after go-live | {{reviewer}} | The success measure is being met | Pending |

## 📝 CHANGE_LOG: Changes after the plan was approved

(TOGAF: Architecture Change Management.) Record each change to scope, target or plan, so later readers know why the work differs from the plan. A large change may need a new pass through the pages, starting at [1. Architecture vision](01_architecture_vision.md).

| Date | Change | Why | What it affects | Approved by |
|---|---|---|---|---|
| 📅 None yet | | | | |
