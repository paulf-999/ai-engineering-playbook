# 🧩 Implementation Overview

**Purpose:** which files deliver each claim in the [README](../../README.md) intro, for anyone checking a claim or finding its code.

| Claim | How It's Built |
|---|---|
| 🛠️ [One-command setup](#️-one-command-setup) | `make install` |
| 🛡️ [AI guardrails](#️-ai-guardrails) | Template, CI checks, standards |
| 🔄 [AI-SDLC](#-ai-sdlc) | Workflow rule and hooks |
| ⚡ [Selective context loading](#-selective-context-loading) | Each rule's top folder |
| 📏 [Evidence](#-evidence) | Checks, measured runs, evals, reviews |

## 🛠️ One-Command Setup

`make install` copies [`src/claude/`](../../src/claude/README.md) into `~/.claude`, or into one repo's `.claude/` folder with `PROJECT=<path>`. The [getting-started guide](../guides/getting_started.md) helps choose.

## 🛡️ AI Guardrails

Three kinds keep AI-written code reviewable and maintainable (see the [AI guardrails guide](../guides/claude/ai_guardrails.md)):

- 📁 **Repo-Wide:** the [PR template](../../.github/pull_request_template.md) asks every PR for testing and risk, and [decision records](../decisions/adr/README.md) keep reasons for big choices.
- ⚙️ **CI Checks:** [`pr_governance.yml`](../../.github/workflows/pr_governance.yml) checks PR size, growth and risk level, though only the [file limit](../guides/claude/ai_guardrails/_all_guardrails/_bespoke_guardrails.md#-reviewable-prs) blocks merging.
- 🤝 **Process:** the [AI PR standards](../../.github/ai_pr_standards.md) ask for a named human author on every PR.

## 🔄 AI-SDLC

Claude agrees a plan before coding, and hooks enforce key steps, per the [workflow](architecture/_workflow.md):

- 📝 **Rule:** [`ai_sdlc_workflow.md`](../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) sets the stages: Intent, Spec, Plan, Feedback loop and Review.
- 🪝 **Hooks:** the [hooks README](../../src/claude/hooks/README.md) lists each, such as the plan check and done check.

## ⚡ Selective Context Loading

- 📏 **Rules:** [`always_on/`](../../src/claude/rules/always_on/), [`path_scoped/`](../../src/claude/rules/path_scoped/) and [`on_demand/`](../../src/claude/rules/on_demand/) load as the [rules README](../../src/claude/rules/README.md) and [tiers](architecture/_tiers.md) describe.
- 🛠️ **Skills and Agents:** [skills](../../src/claude/skills/) and [agents](../../src/claude/agents/) load only when named or matched by description.

## 📏 Evidence

- 💰 **Budget:** a pre-commit check, [`claude_validate_always_on_budget.sh`](../../src/sh/claude_validate_always_on_budget.sh), caps always-on text ([budget and guards](architecture/_budget_and_guards.md)), and `make context_cost` writes the [token report](../../maintenance/context_cost.md).
- 🔍 **Measured Runs:** the [measured runs](../other/rules_evidence/rules_measured.md) compare Claude with and without the rules on dbt, Airflow, SQL and Snowflake, Terraform, Ansible, GitHub Actions and Azure DevOps.
- 🧪 **Evals:** `make evals RULES=1` runs each case in [`evals.yaml`](../../src/claude/rules/evals.yaml) with and without its rule.
- 📏 **Reviews:** each regular review records which parts helped, per the [measures](architecture/_measures.md).
