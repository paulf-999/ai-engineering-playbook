---
paths:
  - "**/*.tf"
---
# 🏗️ Terraform Style Guide & Standards

**Purpose:** how to write and ship Terraform for infrastructure. This team's environments, layout, names, provider pin and pipelines are in [`terraform_team_conventions.md`](terraform_team_conventions.md), which loads with this guide.

## 🏗️ Core Principles

- **Separation by Environment:** each environment is an independent Terraform root module with its own state.
- **Modules for Reuse:** shared resource patterns (roles, warehouses, grants) live in reusable modules, called from environment configurations.
- **Config-Driven:** no credentials or environment-specific values are hardcoded, and a committed template lists the variables local setup needs.
- **Validation-First:** variable inputs are validated with `validation` blocks; naming conventions for Snowflake objects are enforced at the variable level.
- **Infrastructure Only:** Terraform manages infrastructure, such as roles, warehouses, databases and grants, not application logic.
- **Formatting and Hooks:** run `terraform fmt -recursive` before committing, which aligns `=` signs and indents with 2 spaces, and fix a failing pre-commit hook rather than suppress it without a documented reason.
- **Pipelines:** validate and plan every environment on each PR and block the merge on any failure, apply environments in sequence and halt on the first failure, and pull secrets from a secret store at runtime, never from pipeline variables or code.

## 📚 Read on Demand

- [`_rules_on_demand/style_guides/infra/terraform/_structure.md`](../../../on_demand/style_guides/infra/terraform/_structure.md), in your Claude config directory, when adding a module or environment, or deciding what to commit.
- [`_rules_on_demand/style_guides/infra/terraform/_terraform_naming.md`](../../../on_demand/style_guides/infra/terraform/_terraform_naming.md), when naming a Snowflake object, resource, module, variable or output.
- [`_rules_on_demand/style_guides/infra/terraform/_declarations.md`](../../../on_demand/style_guides/infra/terraform/_declarations.md), when declaring a variable or output, or adding a validation block.
- [`_rules_on_demand/style_guides/infra/terraform/_modules.md`](../../../on_demand/style_guides/infra/terraform/_modules.md), when composing modules, using `for_each` or adding a `lifecycle` block.
- [`_rules_on_demand/style_guides/infra/terraform/_providers.md`](../../../on_demand/style_guides/infra/terraform/_providers.md), when pinning, authenticating or configuring the Snowflake provider.
