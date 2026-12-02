# ✅ Design Principles: Evaluation Criteria

**Purpose:** the checks a new component, or one ported from the [old configuration](../README.md#️-the-old-setup), faces when it's added and while it's on trial.

This page is part of the [design principles](../design_principles.md), which also define always-on.

A PR that the [PR template](../../../.github/pull_request_template.md)'s Evaluation Criteria section says needs it answers them there, in the format [its rules](../../../.github/pull_request_template_claude_eval_criteria.md) give, naming any red flag, since the PR's `maintenance/context_cost.md` diff already shows the token change.

- 🧮 **CI Measures:** pre-commit and the tests already check Cost and Rule size, so the table leaves them out.

## 🚪 Review Each File

Each file from the old configuration is reviewed on its own for bloat, and you decide whether to port it as is, port a slimmed version or leave it out. Reviewed files can then share a PR.

- [ ] 🚩 **Red Flags:** the PR names each file that hits a red flag below, or fails a [What shape?](#-what-shape) check, in that standard's Why, with the decision and why.
  - **Ports vs New:** for a port these inform the decision but never block it, while a new component must pass every check.

The flags come from the [review of the old setup](../README.md#-where-complexity-outran-evidence) and the [handover review](../reference_material/core/handover_review.md), and cover how a component loads and enforces, not its topic.

| Red flag | Spotted by | Suggested fix |
|---|---|---|
| 🏋️ **Always-on weight** | No `paths:` setting, or imported into `CLAUDE.md` | Make it path-scoped or on demand |
| 🗣️ **Advisory-only control** | Prose for something that must always hold, such as "never commit to main" | Keep the prose, and consider adding a hook or CI check |

## 🧰 What Shape?

Its shape passes when:

- [ ] 🔁 **No Duplicate:** CI, pre-commit and existing components don't already handle it.
- [ ] 🧭 **Right Mechanism:** its form fits the need, per the table below.
- [ ] 🎚️ **Tier:** it sits in a [tier](../architecture/_tiers.md) that loads only for the tasks that need it, unless every engineer needs it on every task.
- [ ] 🔌 **No Orchestration:** no workflow requires it, so it stays [opt-in](01_principles.md).

| Need | Mechanism |
|---|---|
| 📌 **A fact for every session** | `CLAUDE.md` |
| 📂 **Guidance for certain files** | A path-scoped rule, which loads only when those files are open |
| 🔄 **A multi-step procedure** | A skill |
| 🛡️ **Something that must always hold** | A hook, test or CI check |
| 👥 **A separate context or independent view** | An agent |

## 🧪 Is It Working?

Once it's in use, it passes when:

- [ ] 🧪 **Trial:** at the next [review](01_principles.md#-numbers-and-tests), it has been used and hasn't got in the way.
- [ ] 📈 **Signals:** the PR names an early signal and a later result to watch, such as the component being used as intended, then helpful feedback at the next review.
- [ ] ↩️ **Clean Exit:** one small PR could remove it without breaking anything else.
