# 📜 Architecture decision records

**Purpose:** what an architecture decision record (ADR) is, when to write one, and how to fill one in.

An ADR is a short page that records one lasting decision: what was decided, why, and how risky it is to change. It sits beside the code, so the reason outlives the PR that made it.

## 🧭 When to write one

- ✅ **Write one:** for a rule or design others must follow, such as a CI check or a repo convention.
- 🚫 **Skip it:** for a one-off fix, or a choice that only affects your own PR.

## ✍️ How to add one

1. Copy [`adr_template.md`](adr_template.md) to `NNNN_<topic>.md`, taking the next free number, such as `0003_branch_names.md`.
2. Fill in every field, and link the PRs that made the decision.
3. To replace an ADR, write a new one and set the old one's Status to `superseded by NNNN`.

## 🏷️ Field values

A test checks that every ADR has a Status and an allowed Risk level.

| Field | Values | Meaning |
|---|---|---|
| 🚦 Status | `proposed`, `accepted`, `superseded by NNNN` | Whether the decision is open, in force or replaced |
| 🎚️ Risk level | `low-risk`, `medium-risk`, `high-risk` | The harm from changing or reversing the decision, as the [PR template](../../.github/pull_request_template.md) defines |

## 🗂️ Records

- 📏 [0001: PR size cap](0001_pr_size_cap.md)
- 🚥 [0002: PR risk level](0002_pr_risk_level.md)
