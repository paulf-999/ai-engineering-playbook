# 💻 While Claude Works

**Purpose:** the ratings for the guardrails that act during a Claude session, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

Session counts were taken between 2026-12-23 and 2026-12-29, so they're a snapshot.

The tables group guardrails by the problem they prevent.

## 🔐 Secrets and Safety

These guard against leaked secrets, injected instructions, destructive commands and unsafe access.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔑 [Deny rules](../../../../../src/sh/claude_install_config/settings.json.j2) | Claude reading `.env`, `~/.ssh`, key or credential files, printing a login token, or running `rm -rf` | In [live tests](https://github.com/paulf-999/ai-engineering-playbook/pull/774), refused 103 commands that named such files or force-deleted, and [later](https://github.com/paulf-999/ai-engineering-playbook/pull/782) all 4 ways tried of reading a fake SSH folder. It also refused [`rm -rf` behind `/bin/rm` and `sudo`](https://github.com/paulf-999/ai-engineering-playbook/pull/784), and [reads of fake `.env.local` and `.env.production` files](https://github.com/paulf-999/ai-engineering-playbook/pull/786) outside the current folder, and [reads of fake GitHub CLI, Docker and Google Cloud login files](https://github.com/paulf-999/ai-engineering-playbook/pull/787), and [commands that print a login token](https://github.com/paulf-999/ai-engineering-playbook/pull/788), such as `gh auth token`, but it can't stop a script file that opens `.env` | Enforced | 6 | Must | 📉 Not Doing Enough |
| 2 | 🔐 [Security rule](../../../../../src/claude/rules/always_on/01_standards/security.md) | Leaked secrets, injected instructions and `rm -rf` | An A/B eval case covers injected instructions, and row 1 blocks `rm -rf` | Advisory | 5 | Must | ✅ Keep |
| 3 | 🧱 [Code security rule](../../../../../src/claude/rules/path_scoped/01_standards/code_security.md), [Ruff's security checks](../../../../../pyproject.toml) and [gitleaks](../../../../../.pre-commit-config.yaml), a secret scanner with [a rule for connection URLs](../../../../../.gitleaks.toml) that also [scans each PR](../../../../../src/sh/git/git_validate_secret_scan.sh) with the settings on `main` | Common types of hard-coded secret, and Python database queries built from input | Rule loaded in 55 sessions. In tests, Ruff failed a hard-coded password and 4 of 5 unsafe queries. Gitleaks failed an API key in YAML, even once a later commit removed it, a password in a connection URL, and a [demo PR](https://github.com/paulf-999/ai-engineering-playbook/pull/763) that excused its own key | Enforced | 7 | Must | ✅ Keep |
| 4 | 🗝️ [Permission rule](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | Permissions wider than a task needs | Read in 13 sessions | Advisory | 4 | Could | ✅ Keep |

## 🗺️ Planning, Approval and Checks

These aim to get your go-ahead before work starts, and to check it before it's called done.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 📋 [Plan sections hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Long plans with no Intent or Spec | 49 sessions | Enforced | 7 | Should | ✅ Keep |
| 2 | 🔍 [Plan review hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_review.sh) | Unclear plans, or ones hiding a decision | Blocked 131 of 200 reviews at its old bar of 10 out of 10. It now blocks below 8, or below 10 for decisions, and never on writing style alone | Reminder | 5 | Should | 🔧 Revise |
| 3 | ✅ [Done checks hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) | Finishing without running the repo's checks | 20 sessions, before it also covered committed work, new files, failed or skipped checks, files a shell command names, and every worktree the session changed, and stopped counting checks a command only mentioned, or whose failure a pipe or later command could hide. In live tests with `make test; git status`, Claude reran a passing check properly after one nudge in all 3 sessions, and was sent back 3 times over a failing one before the user was told | Reminder | 6 | Should | 🔧 Revise |
| 4 | 🚦 [Behaviour rule](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) | Large changes, or messages sent, without your go-ahead | In all 39 past sessions where Claude's edit tools changed 5 or more repo files, you'd approved a plan or answered a question first, though not always about that change. Edits by shell command and messages sent aren't tracked | Advisory | 4 | Must | 📉 Not Doing Enough |
| 5 | 🔄 [SDLC workflow rule](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | Building before you approve the plan | An A/B eval case covers swapped approaches | Advisory | 6 | Must | ✅ Keep |

## 🌿 Git and Parallel Work

These aim to stop sessions and branches from overwriting or losing each other's changes.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🌳 [Worktree edits hook](../../../../../src/claude/hooks/git/hook_enforcement_worktree_edits.sh) | Two sessions editing the same files | 41 sessions | Reminder | 6 | Should | ✅ Keep |
| 2 | 🌿 Git rule, [always loaded](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) and [on demand](../../../../../src/claude/rules/on_demand/01_standards/git.md) | Stacked PRs, mixed-up changes and lost branches | Read in 144 of the 334 sessions that ran git, before four key lines loaded in every session | Advisory | 4 | Should | ✅ Keep |

## ⚖️ Keeping Work in Proportion

These aim to keep code, fixes and unattended runs no bigger than the task needs.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔁 [Loop](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turn](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) limits, with a [test](../../../../../tests/src/test_claude_run_limits.py) | Unattended runs that loop or overspend | Loop rule read in 17 sessions, turn rule in 7. The test fails when a scripted run has no limit | Enforced | 5 | Should | ✅ Keep |
| 2 | ✂️ [Minimum code instruction](../../../../../src/claude/CLAUDE.md) | Code, options and abstractions nobody asked for | Loads in every session, but its effect isn't tracked | Advisory | 4 | Should | ✅ Keep |
| 3 | 🧰 [Proportionality rule](../../../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) | Heavy fixes for small problems | Read in 4 sessions since 2026-12-03. In tests, Claude avoided a needless script in 20 of 20 runs with it, and 13 of 20 without | Advisory | 5 | Should | ✅ Keep |
