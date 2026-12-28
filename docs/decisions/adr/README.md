# 📜 Architecture Decision Records (ADRs)

**Purpose:** what an architecture decision record (ADR) is and how to add one.

> [!NOTE]
> An ADR helps a team reach consensus on a decision, and keeps an audit trail of the decisions made and why.

## 📄 ADR Template

- 📄 **Template:** start each new ADR from [`adr_template.md`](adr_template.md), following the steps under How to Add One below.

## ❓ What Is an ADR?

A short page that records one lasting decision and why it was made. It sits beside the code, so the reason outlives the PR.

- 🧱 **Covers:** any choice that's costly to reverse or that others must follow, not just system design.
- 💡 **Why Bother:** newcomers can see why a rule exists, and settled questions aren't reopened without new facts.
- 🚫 **Not:** a how-to guide, a build plan or a changelog.

## 🧭 When to Write One

- ✅ **Write One:** for a rule or design others must follow, such as a CI check or a repo convention.
- ⏭️ **Skip It:** for a one-off fix, or a choice that only affects your own PR.

## ✍️ How to Add One

1. Copy [`adr_template.md`](adr_template.md) into [`log/`](log/) and follow the steps at its top.
2. Pick Status and Risk Level from the table below; a test rejects other values.
3. To replace an ADR, write a new one and set the old one's Status to `superseded by NNNN`. Accepted ADRs aren't edited.

| Field | Values | Meaning |
|---|---|---|
| 🚦 Status | `proposed`, `accepted`, `superseded by NNNN` | Open, in force, or replaced |
| 🎚️ Risk Level | `low-risk`, `medium-risk`, `high-risk` | The harm from reversing the decision, as the [PR template](../../../.github/pull_request_template.md) defines |

## 🗂️ Records

Every ADR is listed in the [ADR log](log/README.md).
