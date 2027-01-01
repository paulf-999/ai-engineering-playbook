# 📐 Design Stage

**Purpose:** rules Claude follows, and engineers can consult, to [turn](#-steps) an accepted [intent](_01_plan_stage.md) into a spec an engineer can plan against, applying policy and [flagging concerns](#-flagging-concerns) while drafting, not in late review.

## 🪜 Steps

1. Read the accepted intent, the codebase it touches, and every applicable rule, skill and policy.
2. Draft the spec, laid out as the Spec section of [Plan layout](../../../always_on/01_standards/ai_sdlc_workflow.md#️-plan-layout), with each policy as a constraint.
3. List the concerns first, such as policies that can't both be met, then the rest of the spec.
4. Answer each open question from the intent, or carry it forward with its owner.
5. Check the spec solves the stated problem and adds nothing the intent didn't ask for.
6. Stop for approval before building.

## 🚩 Flagging Concerns

Flag a concern rather than choose silently:

| Concern | Flag it with |
|---|---|
| ⚔️ Two policies conflict | Both requirements, why they clash, and the options |
| 🕳️ A policy is missing or unclear | What it should decide, and its owner |
| 🚧 A policy can't be met | The gap, the risk and a possible workaround |
| 🔐 Security or personal data | The data and route exposed, per the [security rule](../../../always_on/01_standards/security.md) |

- 👤 **Route:** name each concern's policy owner, so the product owner can settle it before engineering sees the spec.

## ❓ Open Questions

- ✅ **Answered:** record the answer and reason beside it.
- ➡️ **Carried Forward:** say why it can wait, who decides and by when.

## 🖼️ Mock-Ups

- 🎨 **Front-End Work:** mock up the screen from the accepted intent, iterate with the product owner, then build from the agreed version.
- 🔗 **Link It:** name the agreed mock-up in the spec, so the [Test stage](_04_test_stage.md#-screenshot-loop) can compare against it.
- 🧰 **If a Design Tool Is Available:** export its mock-up to the build session.

## 🧾 Example Prompt

```text
Read the accepted intent and draft the spec for our codebase.
Apply every policy available to you.
List concerns first, above all policies that contradict each other.
Answer the intent's open questions, or carry them forward with an owner.
```

## ⚖️ Governance

- ✍️ **Approval:** a person decides whether the spec moves to build, consulting a technical lead on higher-risk work.
- 🗃️ **Evidence:** keep the spec beside its intent, so one shows what was asked for and the other what was decided.
- 🔖 **If Policies Are Versioned:** record the prompt and the skill versions the spec was drafted under.

## 📏 Measures

- ⏱️ **Early Sign:** time from saved intent to saved spec.
- 🔁 **Later Result:** spec edits after the first [`plan.md`](_03_build_stage.md#️-implementation-plan), which show requirements rework.

## 📞 Called By

This rule is invoked by [`rules/on_demand/01_standards/ai_sdlc_stages.md`](../ai_sdlc_stages.md), when turning an intent into a spec or mock-up.
