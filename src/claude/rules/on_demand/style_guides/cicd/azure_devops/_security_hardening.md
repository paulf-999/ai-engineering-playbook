# 🛡️ Security Hardening

**Purpose:** the Azure Pipelines practices that keep secrets, service connections and agents from being abused, following Microsoft's "Secure Azure Pipelines" guidance. This team's pools, triggers and Key Vault steps are in [`azure_devops_team_conventions.md`](../../../../path_scoped/style_guides/cicd/azure_devops_team_conventions.md).

## 🔑 Secrets and Service Connections

- **Key Vault:** link secrets from Azure Key Vault, through a variable group or an `AzureKeyVault@2` step, rather than storing them in pipeline settings.
- **Narrow Filters:** set the Key Vault step's `SecretsFilter` to the secrets the job needs where it can, so a job fetches no more than it uses.
- **Workload Identity:** create Azure service connections with workload identity federation, not a client secret that expires and can leak.
- **Pipeline Permissions:** grant each service connection, variable group and environment to the pipelines that need it, never to all pipelines.

## 🚪 Untrusted Input

- **Fork Builds:** leave "Make secrets available to builds of forks" off, so a fork's PR runs without secrets.
- **Queue-Time Variables:** turn on "Limit variables that can be set at queue time", and list any that may change under `settableVariables`.
- **Shell Arguments:** turn on "Enable shell tasks arguments validation", so a crafted value can't add commands through a task's `arguments`.
- **Untrusted Values:** treat `System.PullRequest.*`, `Build.SourceBranch` and any commit message or PR title as untrusted input.

## 🔒 Templates and Environments

- **Required Templates:** add a "Required template" check on production environments and service connections, so only pipelines that extend the approved template can use them.
- **Approvals:** put approvals and branch control checks on each production environment, allowing only the release branch.
- **Job Scope:** keep "Limit job authorization scope to current project" on, so the job token can't reach other projects.

## 🖥️ Agents

- **Separate Pools:** run PR builds and deploys on different agent pools, so untrusted PR code never runs where deploy credentials live.
- **Clean Workspaces:** set `workspace: clean: all` or `checkout: clean: true` on self-hosted agents, so one run can't leave files for the next.

## 📝 Logs and Artifacts

- **No Secret Output:** never `echo`, run `set -x` or dump `env` in a step that holds a secret, since masking misses transformed values.
- **Derived Secrets:** register any value built from a secret with `##vso[task.setvariable variable=NAME;issecret=true]`, so the logs mask it.
- **Artifacts:** never publish a folder holding credentials, such as `.git/` or a rendered config file, as a pipeline artifact.

## 📞 Called By

This rule is invoked by [`rules/path_scoped/style_guides/cicd/azure_devops.md`](../../../../path_scoped/style_guides/cicd/azure_devops.md), before adding a secret, a service connection, a deploy stage or a third-party task.
