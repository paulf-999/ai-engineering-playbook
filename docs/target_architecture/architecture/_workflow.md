# 🔄 Workflow

**Purpose:** how Claude takes a change from plan to reviewed PR in this repo's setup, for anyone using or changing it. Use it to see what Claude does at each step, what it saves, and which practices came later. Part of the [target architecture](../README.md).

## 🧭 From Plan to PR

| Step | What Happens |
|---|---|
| 🗺️ **Plan first** | Claude works in plan mode, and [saves each approved plan](#️-what-a-plan-holds-and-where-its-saved) if preferences are installed |
| 📝 **Intent and spec** | Claude settles material decisions with the user first, and longer plans open with them |
| 🔁 **Feedback loop** | After files other than markdown change, a [Stop hook](../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) sends Claude back, up to 3 times a turn, to run the checks that define done in [`CLAUDE.md`](../../../CLAUDE.md): `make test` and `pre-commit run --all-files` |
| ✍️ **Commit** | Claude commits once per task, when it's done and its checks pass, per [`git.md`](../../../src/claude/rules/on_demand/01_standards/git.md). A pre-commit hook blocks commits to `main` |
| 👀 **PR review loop** | Claude reviews each PR with `git-review-pr`, checks its diff against any saved Spec, and fixes what it finds in one round |

The design adopts these from Anthropic's [course on AI-native development](../reference_material/core/anthropic_ai_native_sdlc.md#-relevance-to-this-playbook), which has [a lesson on each](../reference_material/core/anthropic_ai_native_sdlc.md#-plays-by-stage). The commit step is the exception, as [DORA advises deciding](../reference_material/core/dora_ai_capabilities.md#-findings-worth-carrying-forward) it.

## 🗂️ What a Plan Holds, and Where It's Saved

- 📐 **Layout:** a plan past the size [`ai_sdlc_workflow.md`](../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) sets opens with an Executive Summary of the material decisions, then Intent and Spec sections.
- 💾 **Saved Files:** the [saved-plans preference](../../../src/claude/README.md#-preferences) gives each approved plan a folder, by year and month, in the Claude config directory's `_plans/active/`. Intent and Spec become `intent.md` and `spec.md`, whose self-reported fields supply the Intent and spec measures.
- 🔀 **Copy in the Repo:** where a [`docs/decisions/claude_change_plans/`](../../decisions/claude_change_plans/README.md) folder exists, `git-create-pr` commits a cleaned copy only when the plan needs line-by-line review or a later Claude session will build from it, in its own PR before the build ([ADR 0012](../../decisions/adr/log/0012_selective_change_plans.md)). In this repo, a plan for a later session goes in a GitHub issue instead ([ADR 0013](../../decisions/adr/log/0013_plan_issues.md)).

## 🪜 Adoption Order

Each practice waits for its prerequisites in the [course's graph](../reference_material/core/anthropic_ai_native_sdlc.md#-overview).

- 🧪 **Evals:** followed their prerequisites, `CLAUDE.md` and the feedback loop. `make evals` runs the trigger cases, or the rule, behaviour (including PR review) or README evals with `RULES=1`, `BEHAVIOUR=1` or `README=1`, and [#234](https://github.com/paulf-999/ai-engineering-playbook/issues/234) tracks the rest.
- 🚀 **CI/CD and Metrics Loops:** adapted as guidance in the [SDLC stage pages](../../../src/claude/rules/on_demand/01_standards/ai_sdlc_stages.md), for repos that deploy a service, unlike this one.
