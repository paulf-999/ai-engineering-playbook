# 🎚️ Tiers

**Purpose:** when each part of this repo's Claude Code setup loads, for anyone adding one or wondering what Claude reads. Use it to find a part's tier, or group, and Claude's tool access. Part of the [target architecture](../README.md).

## 🗂️ The Three Tiers

Every component, meaning one instruction file or automatic check, sits in one tier:

| Tier | Contains | Loads |
|---|---|---|
| 🔒 **Required** | [Core instructions and checks](#-whats-required) | Every session, or every PR |
| 🧰 **Optional** | Skills, agents and on-demand rules | When the engineer or Claude asks |
| 📂 **Task-specific** | Path-scoped rules, whose `paths:` setting names the files they apply to | When a matching file is open |

To place a new component, use the [evaluation criteria](../design_principles/02_evaluation_criteria.md#-what-shape), which match each need to a mechanism, and so a tier.

## 🔒 What's Required

- 📜 **Instructions:** [`CLAUDE.md`](../../../CLAUDE.md), and the [global `CLAUDE.md` template](../../../src/claude/CLAUDE.md) with the rules it always loads.
- 🛂 **Checks:** the [hooks](../../../src/claude/hooks/README.md) a global `make install` registers, `make test` and the CI checks, including the [design guards](_budget_and_guards.md#️-design-guards).
- 🛑 **Adding a Rule Here:** a new one raises the always-on weight [red flag](../design_principles/02_evaluation_criteria.md#-review-each-file), and the always-on budget still caps them all.

## 🔐 Tool Access

- 🔌 **Not Included:** MCP servers or pre-approved actions, so engineers connect their own.
- 🚫 **Blocked:** `make install` adds deny rules for `rm -rf` and reads of `.env` and common private key and credential files, including with `cat`, though a script can still get past them all.
- 🔀 **Not Gated:** pushes, since prompts would stall unattended loops and the `protect_main` ruleset already requires PRs to `main`.
- ➕ **Adding Access:** a PR that ships either gives it the least access it needs, per [`permission_recommendations.md`](../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md), as [DORA advises](../reference_material/core/dora_ai_capabilities.md#-findings-worth-carrying-forward).
