# 🧩 Implementation Overview

**Purpose:** how each claim in the [README](../../README.md) intro is built, with links to the files that deliver it.

## 🛠️ One-Command Setup

What `make install` does:

- 📦 **Copy:** it copies [`src/claude/`](../../src/claude/README.md) into `~/.claude`, or into one repo's `.claude/` folder with `PROJECT=<path>`.
- 🪄 **Guide:** the [getting-started guide](../guides/getting_started.md) covers which install to choose.

## 🛡️ AI Guardrails

Three kinds of guardrail keep AI-written code easy to review and maintain, as the [AI guardrails guide](../guides/claude/ai_guardrails.md) explains:

- 📁 **Repo-Wide:** the [PR template](../../.github/pull_request_template.md) asks every PR for its testing and risk, and [decision records](../decisions/adr/README.md) keep the reasons for big choices.
- ⚙️ **CI Checks:** [`pr_governance.yml`](../../.github/workflows/pr_governance.yml) checks each PR's size, growth and risk level, though only the 20-file limit blocks a merge.
- 🤝 **Process:** the [AI PR standards](../../.github/ai_pr_standards.md) ask for a named human author on every PR.

## 🔄 AI-SDLC

Claude agrees a plan before coding, and hooks enforce the key steps, as the [workflow](architecture/_workflow.md) explains:

- 📝 **Rule:** [`ai_sdlc_workflow.md`](../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) sets the stages: Intent, Spec, Plan, Feedback loop and Review.
- 🪝 **Hooks:** the [hooks README](../../src/claude/hooks/README.md) lists each hook and the step it enforces, such as the plan check and done check.

## ⚡ Selective Context Loading

Each rule's top folder decides when it loads, per the [rules README](../../src/claude/rules/README.md) and the [tiers](architecture/_tiers.md):

- 📏 **Rules:** [`always_on/`](../../src/claude/rules/always_on/), [`path_scoped/`](../../src/claude/rules/path_scoped/) and [`on_demand/`](../../src/claude/rules/on_demand/) load as the rules README describes.
- 🛠️ **Skills and Agents:** [skills](../../src/claude/skills/) and [agents](../../src/claude/agents/) load only when called by name or matched by their description.

## 📏 Evidence

The rules are backed by checks and measured runs:

- 💰 **Budget:** a pre-commit check, [`claude_validate_always_on_budget.sh`](../../src/sh/claude_validate_always_on_budget.sh), caps the always-on text, and `make context_cost` writes the token report to [`maintenance/context_cost.md`](../../maintenance/context_cost.md), per [budget and guards](architecture/_budget_and_guards.md).
- 🔍 **Measured Runs:** the [measured runs](../other/rules_evidence/rules_measured.md) compare Claude with and without the rules, on dbt, Airflow, SQL and Snowflake, Terraform, Ansible, GitHub Actions and Azure DevOps.
- 🧪 **Evals:** [`evals.yaml`](../../src/claude/rules/evals.yaml) holds rule cases, and `make evals RULES=1` runs each with and without its rule.
- 📏 **Reviews:** each regular review records which parts helped, per the [measures](architecture/_measures.md).
