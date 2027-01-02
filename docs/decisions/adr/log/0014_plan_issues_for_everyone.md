# ADR 0014: The Plan Issues Rule Installs for Everyone

- **Status:** accepted
- **Date:** 2027-01-01
- **Risk Level:** high-risk

## 🧩 Problem

[ADR 0013](0013_plan_issues.md) has Claude share this repo's approved plans as GitHub issues, and limits that to this repo. Its rule sat in this repo's own `.claude/rules/`, while the config everyone installs comes from `src/claude/`, so nobody else could use it ([issue #928](https://github.com/paulf-999/ai-engineering-playbook/issues/928)).

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Install it for everyone, active only in repos with the plan template | One source for the rule, and each repo chooses by adding one file | One more line loads in every session |
| ❌ Install it for everyone, active in every repo | Nothing to set up | Posts plans in repos whose owners never asked for it |
| ❌ Keep it in this repo only | No change | Nobody else gets it, and the repo has two places for rules |

## ✅ Decision

These change ADR 0013, and the rest of it stands:

- 🌍 **Where It Applies:** the [plan issues rule](../../../../src/claude/rules/on_demand/01_standards/claude_plan_github_issues.md) is a standard, so every install gets it. Claude follows it only in a repo with `.github/ISSUE_TEMPLATE/claude_plan.md`.
- 🔒 **Private Repos:** the issue holds the plan, with no gist, since anyone with a gist's link can open it.
- 📣 **Say So First:** approving a plan still approves posting it, so the plan must say that first, as people may not know their repo opted in.
- 🤖 **Organisation Repos:** an organisation can't write an issue, so an unattended agent can also build from one by a maintainer the user named.
- 🧾 **No Saved Files:** if the plan's intent, spec and plan files weren't saved, Claude builds them from the approved plan.

## ⚖️ Consequences

- ➕ **Easier:** another repo turns this on by copying the [plan template](../../../../.github/ISSUE_TEMPLATE/claude_plan.md) and rewording its size guide, which describes this repo. Claude creates the `claude-plan` label if it's missing.
- ➖ **Harder:** the rule must suit any repo, and plans in private repos can't be downloaded as separate files.
- 🔁 **To Change It:** supersede this ADR. A repo opts out by deleting its plan template.
