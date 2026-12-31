# 🌍 Common Practice Guardrails

**Purpose:** what to add to any repo where AI writes code, starting with the minimum. Claude can miss a guardrail that's only instructions or a skill, and [Known Gaps](../_known_gaps.md) lists what else gets through.

## 1️⃣ Minimum for Every Repo

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 🗺️ **Agree the plan before the code** | Claude Code's plan mode, and the [`ai_sdlc_workflow.md`](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) instructions | A wrong idea is cheaper to fix in a plan than in code |
| 🚧 **Block merging until tests pass** | [GitHub branch rules](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) on `main` | AI code can look right and still be broken |
| 🤖 **Have a second AI review each PR** | [`git-review-pr`](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) skill, or Claude Code's own `/code-review` | The AI that wrote the code shouldn't be its only judge |
| 🔐 **Scan each PR for secrets and unsafe code** | [`pr_governance.yml`](../../../../../.github/workflows/pr_governance.yml) (gitleaks) and [`ci.yml`](../../../../../.github/workflows/ci.yml) (Ruff) | A quick read misses a leaked password or unsafe query |
| ⛔ **Block risky deletes and password reads** | Blocked list in Claude Code's [`settings.json`](../../../../../src/sh/claude_install_config/settings.json.j2) | One bad command can delete files or expose a login |
| 🕵️ **Treat web pages as untrusted** | [`security.md`](../../../../../src/claude/rules/always_on/01_standards/security.md) instructions, or your own | A page can hide instructions meant for Claude |

## 2️⃣ Add When You Need Them

The last 3 need an admin to set them up, and this repo doesn't run them yet:

| Guardrail | Implemented with | Why it matters |
|---|---|---|
| 👤 **Name an owner for each high-risk file** | [`CODEOWNERS`](../../../../../.github/CODEOWNERS) file | With several owners, the right one is asked to review |
| ✂️ **Ask for less code** | [`CLAUDE.md`](../../../../../src/claude/CLAUDE.md) instructions | Worth adding once AI builds more than you asked for |
| 🩺 **Scan packages every week** | [`pip_audit.yml`](../../../../../.github/workflows/pip_audit.yml) (pip-audit) | If you use open-source packages, a safe one can turn unsafe later |
| 🗄️ **Give Claude read-only access to data** | A separate, read-only database login for Claude, limited to the data it needs | Claude can ignore an instruction, but not a permission it doesn't have |
| 🏢 **Enforce settings across the company** | Claude Code's [managed settings](https://code.claude.com/docs/en/managed-settings) | Anyone can loosen settings on their own machine, but not these |
| 📈 **Track what Claude does and costs** | Claude Code's [OpenTelemetry monitoring](https://code.claude.com/docs/en/monitoring-usage) | You can't spot misuse or rising costs that nobody records |
