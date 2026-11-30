# 📜 Architecture decision records

**Purpose:** what an architecture decision record (ADR) is, when to write one, and how to fill one in.

## ❓ What is an ADR?

An ADR is a short page that records one lasting decision: the problem, the options considered, what was decided, and how risky it is to change. It sits beside the code, so the reason outlives the PR that made it.

- 🧱 **Architecture:** here it means any choice that's costly to reverse or that others must follow, not just system design.
- 🧊 **Fixed once accepted:** an ADR records a decision at a point in time, so a later change gets a new ADR rather than an edit.
- 📚 **Origin:** Michael Nygard proposed the format in [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (2011), and [adr.github.io](https://adr.github.io/) collects common variants.

## 💡 Why keep them

Without a record, the reason for a rule lives only in an old PR or in someone's head. ADRs help in three ways:

- 🔍 **Findable reasons:** a newcomer can read why a rule exists before questioning or changing it.
- 🔁 **No re-arguing:** a settled question points to its ADR, so it isn't reopened without new facts.
- ⚖️ **Visible trade-offs:** each ADR names what got harder, so a later change starts from known costs.

## 🆚 What an ADR isn't

- 📘 **Not a guide:** how-to steps go in [`docs/guides/`](../guides/), and an ADR links to them.
- 🗺️ **Not a plan:** an ADR records a decision already made, not the work to build it.
- 📝 **Not a changelog:** routine changes live in git history, and only lasting decisions get an ADR.

## 🧭 When to write one

- ✅ **Write one:** for a rule or design others must follow, such as a CI check or a repo convention.
- 🚫 **Skip it:** for a one-off fix, or a choice that only affects your own PR.

## ✍️ How to add one

Follow the steps at the top of [`adr_template.md`](adr_template.md). To replace an ADR, write a new one and set the old one's Status to `superseded by NNNN`.

## 🏷️ Field values

A test checks that every ADR has a Status and an allowed Risk level.

| Field | Values | Meaning |
|---|---|---|
| 🚦 Status | `proposed`, `accepted`, `superseded by NNNN` | Whether the decision is open, in force or replaced |
| 🎚️ Risk level | `low-risk`, `medium-risk`, `high-risk` | The harm from changing or reversing the decision, as the [PR template](../../.github/pull_request_template.md) defines |

## 🗂️ Records

- 📏 [ADR 0001: PR size cap](0001_pr_size_cap.md)
- 🚥 [ADR 0002: PR risk level](0002_pr_risk_level.md)
