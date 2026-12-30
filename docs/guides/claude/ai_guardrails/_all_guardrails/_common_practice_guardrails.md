# 🌍 Common Practice Guardrails

**Purpose:** what to add to any repo where AI writes code, starting with the minimum.

## 1️⃣ Minimum for Every Repo

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 🗺️ **Agree the plan before the code** | Claude Code's plan mode, and the [`ai_sdlc_workflow.md`](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) instructions | A wrong idea is cheaper to fix in a plan than in code |
| 🚧 **Block merging until tests pass** | [GitHub branch rules](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) on `main` | AI code can look right and still be broken |
| 🤖 **Have a second AI review each PR** | [`git-review-pr`](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) skill | The AI that wrote the code shouldn't be its only judge |
| 🔐 **Scan each PR for secrets and unsafe code** | [`pr_governance.yml`](../../../../../.github/workflows/pr_governance.yml) (gitleaks) and [`ci.yml`](../../../../../.github/workflows/ci.yml) (Ruff) | A quick read misses a leaked password or unsafe query |
| ⛔ **Block actions you can't undo** | Blocked list in Claude Code's [`settings.json`](../../../../../src/sh/claude_install_config/settings.json.j2) | One bad command can delete files or expose a login |
| 🕵️ **Treat web pages as untrusted** | [`security.md`](../../../../../src/claude/rules/always_on/01_standards/security.md) instructions | A page can hide instructions meant for Claude |

## 2️⃣ Add When You Need Them

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 👤 **Name an owner for each high-risk file** | [`CODEOWNERS`](../../../../../.github/CODEOWNERS) file | The right person is asked to review risky changes |
| ✂️ **Ask for less code** | [`CLAUDE.md`](../../../../../src/claude/CLAUDE.md) instructions | AI tends to add more than you asked for |
| 🩺 **Scan packages every week** | [`pip_audit.yml`](../../../../../.github/workflows/pip_audit.yml) (pip-audit) | A package that was safe at merge may not stay safe |
