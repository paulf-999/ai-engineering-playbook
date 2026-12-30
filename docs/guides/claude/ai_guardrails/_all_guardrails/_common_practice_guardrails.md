# 🌍 Common Practice Guardrails

**Purpose:** the guardrails most teams would have, starting with the 7 that do most to make vibe-coded code, written mainly by prompting AI, follow best practice, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

## 🏆 Ranked by Theme

The themes run from tested, to secure, reviewed and planned code. Tested comes first because it applies to every change.

### 🧪 Tested Code

| Rank | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🚧 [Required checks](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings), backed by branch protection | Merging while the tests, linting, PR file limit or secret scan fail, and pushing straight to `main` | Not counted | Enforced | – | Must | – |
| 2 | ✅ [Done checks hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) | Finishing without running the repo's checks | 20 sessions, before it also covered committed work, new files, failed or skipped checks, files a shell command names, and every worktree the session changed, and stopped counting checks a command only mentioned, or whose failure a pipe or later command could hide. In live tests with `make test; git status`, Claude reran a passing check properly after one nudge in all 3 sessions, and was sent back 3 times over a failing one before the user was told | Reminder | 6 | Should | 🔧 Revise |

### 🔐 Secure Code

| Rank | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 3 | 🔑 [Secret scan](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | Merging a PR whose commits hold a secret the scanner recognises | Not counted | Enforced | – | Must | – |
| 4 | 🧱 [Code security rule](../../../../../src/claude/rules/path_scoped/01_standards/code_security.md), [Ruff's security checks](../../../../../pyproject.toml) and [gitleaks](../../../../../.pre-commit-config.yaml), a secret scanner with [a rule for connection URLs](../../../../../.gitleaks.toml) that also [scans each PR](../../../../../src/sh/git/git_validate_secret_scan.sh) with the settings on `main` | Common types of hard-coded secret, and Python database queries built from input | Rule loaded in 55 sessions. In tests, Ruff failed a hard-coded password and 4 of 5 unsafe queries. Gitleaks failed an API key in YAML, even once a later commit removed it, a password in a connection URL, and a [demo PR](https://github.com/paulf-999/ai-engineering-playbook/pull/763) that excused its own key | Enforced | 7 | Must | ✅ Keep |
| 5 | 🩺 [pip-audit](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | Python packages with known vulnerabilities going unnoticed | Not counted | Reported | – | Should | – |

### 👓 Reviewed Code

| Rank | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 6 | 🤖 [AI code review](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) | Merging a PR before its quality, complexity, testing and security have been reviewed | Not counted | Advisory | – | Must | – |

### 🗺️ Planned Code

| Rank | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 7 | 🔄 [SDLC workflow rule](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | Building before you approve the plan | An A/B eval case covers swapped approaches | Advisory | 6 | Must | ✅ Keep |

## 🧰 Other Common Practice

These aren't ranked against the tables above, and run from Must to Won't have.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 8 | 🔑 [Deny rules](../../../../../src/sh/claude_install_config/settings.json.j2) | Claude reading `.env`, `~/.ssh`, key or credential files, printing a login token, or running `rm -rf` | In [live tests](https://github.com/paulf-999/ai-engineering-playbook/pull/774), refused 103 commands that named such files or force-deleted, and [later](https://github.com/paulf-999/ai-engineering-playbook/pull/782) all 4 ways tried of reading a fake SSH folder. It also refused [`rm -rf` behind `/bin/rm` and `sudo`](https://github.com/paulf-999/ai-engineering-playbook/pull/784), and [reads of fake `.env.local` and `.env.production` files](https://github.com/paulf-999/ai-engineering-playbook/pull/786) outside the current folder, and [reads of fake GitHub CLI, Docker and Google Cloud login files](https://github.com/paulf-999/ai-engineering-playbook/pull/787), and [commands that print a login token](https://github.com/paulf-999/ai-engineering-playbook/pull/788), such as `gh auth token`, but it can't stop a script file that opens `.env` | Enforced | 6 | Must | 📉 Not Doing Enough |
| 9 | 🔐 [Security rule](../../../../../src/claude/rules/always_on/01_standards/security.md) | Leaked secrets, injected instructions and `rm -rf` | An A/B eval case covers injected instructions, and row 8 blocks `rm -rf` | Advisory | 5 | Must | ✅ Keep |
| 10 | 🚦 [Behaviour rule](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) | Large changes, or messages sent, without your go-ahead | In all 39 past sessions where Claude's edit tools changed 5 or more repo files, you'd approved a plan or answered a question first, though not always about that change. Edits by shell command and messages sent aren't tracked | Advisory | 4 | Must | 📉 Not Doing Enough |
| 11 | 🌿 Git rule, [always loaded](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) and [on demand](../../../../../src/claude/rules/on_demand/01_standards/git.md) | Stacked PRs, mixed-up changes and lost branches | Read in 144 of the 334 sessions that ran git, before four key lines loaded in every session | Advisory | 4 | Should | ✅ Keep |
| 12 | ✂️ [Minimum code instruction](../../../../../src/claude/CLAUDE.md) | Code, options and abstractions nobody asked for | Loads in every session, but its effect isn't tracked | Advisory | 4 | Should | ✅ Keep |
| 13 | 👓 [Read-only code reviewer](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) | A reviewer editing the code it judges | Its tool list has no edit or shell tool | Enforced | 9 | Should | ✅ Keep |
| 14 | 🔁 [Loop](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turn](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) limits, with a [test](../../../../../tests/src/test_claude_run_limits.py) | Unattended runs that loop or overspend | Loop rule read in 17 sessions, turn rule in 7. The test fails when a scripted run has no limit | Enforced | 5 | Should | ✅ Keep |
| 15 | 🗝️ [Permission rule](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | Permissions wider than a task needs | Read in 13 sessions | Advisory | 4 | Could | ✅ Keep |
| 16 | 👤 [Code owners](../../../../target_architecture/architecture/_budget_and_guards.md#️-design-guards) | Changes to high-risk files going unnoticed | Not counted | Reported | – | Won't | – |
