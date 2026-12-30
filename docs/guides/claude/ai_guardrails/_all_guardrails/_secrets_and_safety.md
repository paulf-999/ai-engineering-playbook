# 🔐 Secrets and Safety

**Purpose:** the ratings for the guardrails against leaked secrets, injected instructions, destructive commands and unsafe access, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

## 🌍 Common Practice

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔑 [Deny rules](../../../../../src/sh/claude_install_config/settings.json.j2) | Claude reading `.env`, `~/.ssh`, key or credential files, printing a login token, or running `rm -rf` | In [live tests](https://github.com/paulf-999/ai-engineering-playbook/pull/774), refused 103 commands that named such files or force-deleted, and [later](https://github.com/paulf-999/ai-engineering-playbook/pull/782) all 4 ways tried of reading a fake SSH folder. It also refused [`rm -rf` behind `/bin/rm` and `sudo`](https://github.com/paulf-999/ai-engineering-playbook/pull/784), and [reads of fake `.env.local` and `.env.production` files](https://github.com/paulf-999/ai-engineering-playbook/pull/786) outside the current folder, and [reads of fake GitHub CLI, Docker and Google Cloud login files](https://github.com/paulf-999/ai-engineering-playbook/pull/787), and [commands that print a login token](https://github.com/paulf-999/ai-engineering-playbook/pull/788), such as `gh auth token`, but it can't stop a script file that opens `.env` | Enforced | 6 | Must | 📉 Not Doing Enough |
| 2 | 🔐 [Security rule](../../../../../src/claude/rules/always_on/01_standards/security.md) | Leaked secrets, injected instructions and `rm -rf` | An A/B eval case covers injected instructions, and row 1 blocks `rm -rf` | Advisory | 5 | Must | ✅ Keep |
| 3 | 🧱 [Code security rule](../../../../../src/claude/rules/path_scoped/01_standards/code_security.md), [Ruff's security checks](../../../../../pyproject.toml) and [gitleaks](../../../../../.pre-commit-config.yaml), a secret scanner with [a rule for connection URLs](../../../../../.gitleaks.toml) that also [scans each PR](../../../../../src/sh/git/git_validate_secret_scan.sh) with the settings on `main` | Common types of hard-coded secret, and Python database queries built from input | Rule loaded in 55 sessions. In tests, Ruff failed a hard-coded password and 4 of 5 unsafe queries. Gitleaks failed an API key in YAML, even once a later commit removed it, a password in a connection URL, and a [demo PR](https://github.com/paulf-999/ai-engineering-playbook/pull/763) that excused its own key | Enforced | 7 | Must | ✅ Keep |
| 4 | 🗝️ [Permission rule](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) | Permissions wider than a task needs | Read in 13 sessions | Advisory | 4 | Could | ✅ Keep |
| 5 | 🔒 [Review secret check](../../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh) | Posting a secret in a PR comment | On 2026-12-29, posted 8 reviews and refused 1, a false alarm over sample text | Enforced | 6 | Should | ✅ Keep |

## 🏠 This Repo's Own

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 6 | 🙈 [Prompt log masking](../../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) | Secrets written to a prompt report | Not tracked. In tests, masked common key formats, password-like values, including after a flag such as `--password`, passwords in connection URLs and `curl -u` logins, and bearer tokens. It changed none of 6,760 real prompts by mistake | Enforced | 5 | Should | ✅ Keep |
