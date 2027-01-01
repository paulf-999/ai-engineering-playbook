# 🔨 Build Stage

**Purpose:** rules Claude follows, and engineers can consult, to [plan a change](#️-implementation-plan), build it and keep the plan true. They also cover [merged plans](#-build-from-a-merged-plan), [steering Claude](#-guidance-and-guardrails) and [parallel work](#-parallel-work).

## 🗺️ Implementation Plan

1. Work in plan mode, from the approved [intent](_01_plan_stage.md) and [spec](_02_design_stage.md).
2. Name the files that change, the order of work, the risks, and the proof each step worked.
3. Challenge it: what could break, which step is riskiest, and which options were rejected and why?
4. Refine it until a stranger to the conversation could build from it alone.
5. Get the plan approved before editing, then keep it outside every repo, unless it [merges first](#-build-from-a-merged-plan).

Add no headings for these. Place each in a section [Plan layout](../../../always_on/01_standards/ai_sdlc_workflow.md#️-plan-layout) allows, such as rejected options under **Why** in the Spec.

- 🍰 **Vertical Slices:** split multi-phase work so each phase works end to end, such as one report from source to dashboard, rather than one layer at a time.
- 🔀 **Departures:** when work departs from the plan, update the plan in the same turn.
  - **Which Copy:** the saved plan, or the [merged one](#-build-from-a-merged-plan) if you're building from it.
  - **Material Choice:** ask before departing.
- 🧮 **Plan Figures:** before a figure justifies the work, such as a count of past mistakes, run the command that produces it, and show both in the plan.
- 🕰️ **Old Behaviour:** when a change alters what something does, search the docs for the old behaviour and update them in the same PR.

## 🤝 Build from a Merged Plan

A plan that needs line-by-line review, or that a later session will build from, merges in its own PR before any code is written. Its `3_plan.md`, in `docs/decisions/claude_change_plans/`, then says `⏳ Approved, not built`:

1. Check who owns the build: the plan PR's author, unless that PR names someone else. Ask before building another person's.
2. Branch from an up-to-date `main`, using the name on the plan's `**Branch:**` line.
3. Check the plan still fits `main`, comparing the files and behaviour it names with what has merged since. If it doesn't, stop and say what changed.
4. Work from the merged files, not a private copy, and update each step's status in `3_plan.md` as you go.
5. Raise the PR with `git-create-pr`, which links the plan and marks it `✅ Built`.

## ✋ When to Edit without per-Edit Prompts

The user chooses the permission mode. Suggest accepting edits automatically only when all these hold:

- 📐 **Tight Spec:** the approved plan leaves no material choice open.
- 💥 **Small Blast Radius:** a mistake is contained and easy to reverse.
- 🧪 **Covered Code:** tests Claude can run already check the behaviour.
- 🛡️ **Guardrails:** hooks or permissions block the unsafe actions.

Review then moves from each edit to the finished artefacts.

## 📌 Source of Truth

For each artefact, such as a requirement or design, name one authoritative system, and have the rest link to it:

| Choice | How it works |
|---|---|
| 🌿 Repo | Files are the record, and other tools link to them |
| 🎫 Existing tool, such as Jira | Read the record first, then write the outcome back once approved |
| 🔗 Linkage, the minimum | The file names the record ID, and the record names the file or commit |

## 🧠 Guidance and Guardrails

- 📘 **`CLAUDE.md`:** hold what a new joiner needs, under a page, and propose a correction once Claude makes a mistake twice.
- 🧰 **Skills:** write one for knowledge that must be applied consistently, with a policy owner, and test several phrasings trigger it.
- 🪝 **Hooks:** back a policy that must always hold, such as protected paths or formatting, since a skill only advises.
- ⚡ **Hook Speed:** keep them fast and scoped to the changed file, leaving full test runs to the commit or PR.
- 🚦 **Approval Prompts:** keep hook prompts for [Deploy stage](_05_deploy_stage.md#-approval-gates) gates, so parallel sessions aren't held up. Per-edit prompts follow [the conditions above](#-when-to-edit-without-per-edit-prompts).

Read the [guiding principles](../claude_config/guiding_principles.md) before changing these.

## 🔀 Parallel Work

- 🧩 **Split:** run tasks in parallel only when they touch different files, and the rest in order.
- 🌳 **Isolate:** give each session its own worktree, as [`git.md`](../git.md) sets out.
- 👀 **Limit:** start with two or three, adding sessions only while review keeps up.
- 🤖 **Subagents:** use one for a repeated, scoped job, such as research or a final check, with only the tools it needs.

## ⚖️ Governance

- ✍️ **Approval:** an engineer approves routine plans, and a technical lead or architect approves higher-risk ones.
- 🗃️ **Evidence:** keep the approved plan and its updates, then check the diff against the Spec.
- 📜 **Config Changes:** review `CLAUDE.md`, skill and hook changes as code, with the policy owner's sign-off.

## 📏 Measures

- ⏱️ **Early Signs:** changes merged from the first pass, repeated mistakes, and time for a policy change to reach its skill.
- 🔁 **Later Results:** rework per change, whether the merged diff matches the plan, and time to a new joiner's first merged PR.
- 🔀 **Parallel Work:** sessions per engineer while review quality holds, then changes merged per week beside rework.

## 📞 Called By

This rule is invoked by [`rules/on_demand/01_standards/ai_sdlc_stages.md`](../ai_sdlc_stages.md), when writing an implementation plan, building from one or running parallel sessions.
