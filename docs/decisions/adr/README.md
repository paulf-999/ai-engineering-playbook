# 📜 Architecture Decision Records (ADRs)

**Purpose:** what architecture decision records (ADRs) are, for anyone making a lasting decision. The [ADR log](log/README.md) lists all.

| To | See |
|---|---|
| ❓ Learn | [What Is an ADR?](#-what-is-an-adr) |
| 🧭 Decide | [When to Write One](#-when-to-write-one) |
| ✍️ Write | [How to Add One](#️-how-to-add-one) |

## ❓ What Is an ADR?

A short page that records one lasting decision and why it was made. It sits beside the code, so the reason outlives the PR.

- 🧱 **Covers:** any choice that's costly to reverse or that others must follow, not just system design.
- 🤝 **Why Bother:** it helps a team reach consensus and keeps an audit trail of what was decided and why. Newcomers can see why a rule exists, and settled questions aren't reopened without new facts.
- 🚫 **Not:** a how-to guide, a build plan or a changelog.

## 🧭 When to Write One

- ✅ **Write One:** for a rule or design others must follow, such as a CI check or a repo convention.
- ⏭️ **Skip It:** for a one-off fix, or a choice that only affects your own PR.

## ✍️ How to Add One

1. Copy [`adr_template.md`](adr_template.md) into [`log/`](log/) and follow the steps at its top.
2. Pick Status and Risk Level from the table below; a test rejects other values.
3. To replace an ADR, write a new one and set the old one's Status to `superseded by NNNN`. Accepted ADRs aren't otherwise edited.

| Field | Values | Meaning |
|---|---|---|
| 🚦 Status | `proposed`, `accepted`, `superseded by NNNN` | Open, in force, or replaced |
| 🎚️ Risk Level | `low-risk`, `medium-risk`, `high-risk` | The harm from reversing the decision, as the [PR template](../../../.github/pull_request_template.md) defines |
