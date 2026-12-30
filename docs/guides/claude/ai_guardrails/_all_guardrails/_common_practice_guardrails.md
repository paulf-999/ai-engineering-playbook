# 🌍 Common Practice Guardrails

**Purpose:** the checks and instructions most teams would use to keep AI-written code safe and well made, as part of [All Guardrails](../_all_guardrails.md).

Themes closest to the code come first, so a Must can rank low, and the most needed guardrails lead each theme. Every table uses the same terms:

- 🧩 **Under Each Name:** the file or setting behind the guardrail. A rule is text Claude is asked to follow, a skill is a step-by-step guide for one job, an agent is a helper Claude with limited tools, a hook is a script that runs as Claude works, and a check is a test GitHub runs.
- 💪 **Strength:** Enforced blocks the problem, Reminder sends Claude back up to 3 times and then lets it carry on, Reported flags it on a PR that can still merge, and Advisory is an instruction Claude could miss.
- 🎯 **MoSCoW:** how much this repo needs it, as a Must, Should, Could or Won't have (it's in place, but this repo doesn't need it yet).

## 🧪 Tested and Reviewed Code

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 1 | 🚧 **Key checks must pass before merging**<br>[GitHub's merge settings](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) | Merging while tests, code style checks or the secret scan fail, and pushing straight to `main` | Enforced | Must |
| 2 | 🤖 **AI code review**<br>[`git-review-pr`](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) skill | Quality and security problems going unnoticed | Advisory | Must |
| 3 | ✅ **Claude is sent back if the tests haven't passed**<br>[`hook_enforcement_done_checks`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) hook | Claude saying work is done when the tests failed or never ran | Reminder | Should |
| 4 | 👓 **AI reviewer that can't edit code**<br>[`code-reviewer`](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) agent | The reviewer changing the code it's judging | Enforced | Should |
| 5 | 👤 **Named owners for high-risk files**<br>[`CODEOWNERS`](../../../../../.github/CODEOWNERS) file | Changes to those files going unnoticed | Reported | Won't |

## 🔐 Secure Code

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 6 | 🔑 **Secret scan**<br>[`git_validate_secret_scan`](../../../../../src/sh/git/git_validate_secret_scan.sh) check, using [gitleaks](../../../../../.gitleaks.toml), which also [runs on each commit](../../../../../.pre-commit-config.yaml) | Passwords and API keys being merged | Enforced | Must |
| 7 | 🧱 **Security checks on Python code**<br>[Ruff](../../../../../pyproject.toml), a code checker, plus the [`code_security`](../../../../../src/claude/rules/path_scoped/01_standards/code_security.md) rule | Common mistakes, such as unsafe database queries | Enforced | Must |
| 8 | 🩺 **Package vulnerability scan**<br>[`pip_audit`](../../../../../.github/workflows/pip_audit.yml) check | Python packages with known security holes going unnoticed | Reported | Should |

## 🗺️ Planned and Controlled Work

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 9 | 🔄 **Plan agreed before coding**<br>[`ai_sdlc_workflow`](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) rule | Claude building something you haven't agreed to | Advisory | Must |
| 10 | 🚦 **Go-ahead before big changes**<br>[`behaviour`](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) rule | Claude changing many files, or sending messages, without asking | Advisory | Must |
| 11 | ✂️ **Only the code you asked for**<br>[`CLAUDE.md`](../../../../../src/claude/CLAUDE.md) instructions | Extra features and needless complexity | Advisory | Should |
| 12 | 🌿 **Safe Git habits**<br>[`git`](../../../../../src/claude/rules/on_demand/01_standards/git.md) rule | Lost branches, and unrelated changes getting mixed together | Advisory | Should |
| 13 | 🔁 **Limits on unattended runs**<br>[`test_claude_run_limits`](../../../../../tests/src/test_claude_run_limits.py) check, plus rules on [loops](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turns](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | Scripts that start Claude with no limit on turns or time, so it could loop or overspend | Enforced | Should |

## 🗝️ Safe Access

| Rank | Guardrail | What it stops | Strength | MoSCoW |
|---|---|---|---|---|
| 14 | ⛔ **Blocked files and commands**<br>[Claude Code settings](../../../../../src/sh/claude_install_config/settings.json.j2) | Claude opening password files, printing login tokens or force-deleting folders | Enforced | Must |
| 15 | 🔐 **Security instructions**<br>[`security`](../../../../../src/claude/rules/always_on/01_standards/security.md) rule | Claude leaking secrets, or obeying commands hidden in a web page | Advisory | Must |
| 16 | 🎟️ **Fewest permissions needed**<br>[`permission_recommendations`](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) rule | Claude being allowed to do more than a task needs | Advisory | Could |
