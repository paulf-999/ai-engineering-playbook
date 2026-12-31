# ✅ Design Principles: Evaluation Criteria

**Purpose:** the checks a new component, such as a rule or skill, faces, for anyone adding one or porting it from the [old configuration](../README.md#️-the-old-setup). Part of the [design principles](../design_principles.md), which also define always-on.

| When | Check |
|---|---|
| 🚪 Before the PR | [Review Each File](#-review-each-file) |
| 🧰 Before the PR | [What Shape?](#-what-shape) |
| 🧪 On trial | [Is It Working?](#-is-it-working), with signals and clean exit settled before the PR |

A new component must pass every check. For a port, the first two inform the decision but never block it.

## 🚪 Review Each File

- [ ] 🚩 **Red Flags:** the PR's Additional Details names each file that hits a red flag below, or fails a [What shape?](#-what-shape) check, with the decision and why.

| Red flag | Spotted by | Suggested fix |
|---|---|---|
| 🏋️ **Always-on weight** | No `paths:` setting, or imported into `CLAUDE.md` | Make it path-scoped or on demand |
| 🗣️ **Advisory-only control** | Prose for something that must always hold, such as "never commit to main" | Keep the prose, and consider a hook or CI check |

- ♻️ **Ports:** review each old file on its own for bloat, then port it as is, slim it or leave it out. Several can share a PR.
- 🧮 **Not Listed:** Cost and Rule size, which CI checks. See the PR's `maintenance/context_cost.md` diff.
- 📖 **Source:** the [review of the old setup](../README.md#-where-complexity-outran-evidence) and the [handover review](../reference_material/core/handover_review.md). The flags cover how a component loads and enforces, not its topic.

## 🧰 What Shape?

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

- [ ] 🧪 **Trial:** at the next [review](01_principles.md#-numbers-and-tests), it has been used and hasn't got in the way.
- [ ] 📈 **Signals:** the PR names an early signal and a later result to watch, such as the component being used as intended, then helpful feedback at the next review.
- [ ] ↩️ **Clean Exit:** one small PR could remove it without breaking anything else.
