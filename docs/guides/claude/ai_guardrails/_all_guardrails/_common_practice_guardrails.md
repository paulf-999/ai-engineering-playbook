# 🌍 Common Practice Guardrails

**Purpose:** 16 checks and instructions that keep AI-written code safe and well made, and how to reuse them in any repo, as part of [All Guardrails](../_all_guardrails.md).

## 🚚 Use These in Your Repo

Start with Install, since one command brings 10 of the 16. The last column of each table below says which label applies:

| Label | What to do | Ranks |
|---|---|---|
| 📦 **Install** | From a clone of this repo, run `make install PROJECT=<path to your repo> HOOKS=1`, then commit your repo's `.claude/` folder | 2 to 4, 9 to 12, 14 to 16 |
| 📋 **Copy** | Copy and adapt the [files listed at the end](#-files-to-copy) | 5 to 8, 13 |
| ⚙️ **Switch on** | Ask an admin of your GitHub repo to require PRs and passing checks on `main` | 1 |

- 🛟 **Existing Files:** the install only writes to `.claude/`, and backs up any file it replaces. The [getting-started guide](../../../getting_started.md) covers what changes and how to undo it.
- 🎁 **What Else Installs:** some [bespoke guardrails](_bespoke_guardrails.md), such as the plan checks, and [dbt and Airflow rules](../../../getting_started.md#-what-the-rules-assume) that follow one team's conventions. The install has no option to leave these out.
- 🤖 **Rank 2 Is Run by Hand:** type `/git-review-pr <PR number>` in Claude Code to review a PR.
- ✅ **Rank 3 Needs a Line from You:** in the `CLAUDE.md` at the top of your repo, add a "Done means" line with your test commands in backticks, as [this repo's](../../../../../CLAUDE.md) does. `HOOKS=1` is what installs this guardrail.
- 🚧 **Rank 1 Makes Checks Count:** a copied check can't block a merge until GitHub requires it, so add your own test job and each copied check to the required list.

## 🔑 How to Read the Tables

Themes closest to the code come first, so a Must can rank low, and the most needed guardrails lead each theme:

- 🧩 **Under Each Name:** the file or setting behind the guardrail. A rule is text Claude is asked to follow, a skill is a step-by-step guide for one job, an agent is a helper Claude with limited tools, a hook is a script that runs as Claude works, and a check is a test GitHub runs.
- 💪 **Strength:** Enforced blocks the problem, Reminder sends Claude back up to 3 times and then lets it carry on, Reported flags it on a PR that can still merge, and Advisory is an instruction Claude could miss.
- 🎯 **MoSCoW:** how much this repo needs it, as a Must, Should, Could or Won't have, so rate it again for yours. Named owners are a Won't here because there's one maintainer, but a team may well need them.

## 🧪 Tested and Reviewed Code

| Rank | Guardrail | What it stops | Strength | MoSCoW | How to add it |
|---|---|---|---|---|---|
| 1 | 🚧 **Key checks must pass before merging**<br>[GitHub's merge settings](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) | Merging while a required check fails, such as the tests or secret scan, and pushing straight to `main` | Enforced | Must | Switch on |
| 2 | 🤖 **AI code review**<br>[`git-review-pr`](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) skill | Quality and security problems going unnoticed | Advisory | Must | Install |
| 3 | ✅ **Claude is sent back if the tests haven't passed**<br>[`hook_enforcement_done_checks`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) hook | Claude saying work is done when the tests failed or never ran | Reminder | Should | Install |
| 4 | 👓 **AI reviewer that can't edit code**<br>[`code-reviewer`](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) agent | The reviewer changing the code it's judging | Enforced | Should | Install |
| 5 | 👤 **Named owners for high-risk files**<br>[`CODEOWNERS`](../../../../../.github/CODEOWNERS) file | Changes to those files going unnoticed | Reported | Won't | Copy |

## 🔐 Secure Code

| Rank | Guardrail | What it stops | Strength | MoSCoW | How to add it |
|---|---|---|---|---|---|
| 6 | 🔑 **Secret scan**<br>[`git_validate_secret_scan`](../../../../../src/sh/git/git_validate_secret_scan.sh) check, using [gitleaks](../../../../../.gitleaks.toml), which also [runs on each commit](../../../../../.pre-commit-config.yaml) | Passwords and API keys being merged | Enforced | Must | Copy |
| 7 | 🧱 **Security checks on Python code**<br>[Ruff](../../../../../pyproject.toml), a code checker, plus the [`code_security`](../../../../../src/claude/rules/path_scoped/01_standards/code_security.md) rule | Common mistakes, such as unsafe database queries | Enforced | Must | Copy |
| 8 | 🩺 **Package vulnerability scan**<br>[`pip_audit`](../../../../../.github/workflows/pip_audit.yml) check | Python packages with known security holes going unnoticed | Reported | Should | Copy |

## 🗺️ Planned and Controlled Work

| Rank | Guardrail | What it stops | Strength | MoSCoW | How to add it |
|---|---|---|---|---|---|
| 9 | 🔄 **Plan agreed before coding**<br>[`ai_sdlc_workflow`](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) rule | Claude building something you haven't agreed to | Advisory | Must | Install |
| 10 | 🚦 **Go-ahead before big changes**<br>[`behaviour`](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) rule | Claude changing many files, or sending messages, without asking | Advisory | Must | Install |
| 11 | ✂️ **Only the code you asked for**<br>[`CLAUDE.md`](../../../../../src/claude/CLAUDE.md) instructions | Extra features and needless complexity | Advisory | Should | Install |
| 12 | 🌿 **Safe Git habits**<br>[`git`](../../../../../src/claude/rules/on_demand/01_standards/git.md) rule | Lost branches, and unrelated changes getting mixed together | Advisory | Should | Install |
| 13 | 🔁 **Limits on unattended runs**<br>[`test_claude_run_limits`](../../../../../tests/src/test_claude_run_limits.py) check, plus rules on [loops](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turns](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | Scripts that start Claude with no limit on turns or time, so it could loop or overspend | Enforced | Should | Copy |

## 🗝️ Safe Access

| Rank | Guardrail | What it stops | Strength | MoSCoW | How to add it |
|---|---|---|---|---|---|
| 14 | ⛔ **Blocked files and commands**<br>[Claude Code settings](../../../../../src/sh/claude_install_config/settings.json.j2) | Claude opening password files, printing login tokens or force-deleting folders | Enforced | Must | Install |
| 15 | 🔐 **Security instructions**<br>[`security`](../../../../../src/claude/rules/always_on/01_standards/security.md) rule | Claude leaking secrets, or obeying commands hidden in a web page | Advisory | Must | Install |
| 16 | 🎟️ **Fewest permissions needed**<br>[`permission_recommendations`](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) rule | Claude being allowed to do more than a task needs | Advisory | Could | Install |

## 📋 Files to Copy

Keep each file at the same path as in this repo, since they refer to each other:

| Rank | Guardrail | What to copy |
|---|---|---|
| 5 | 👤 Named owners for high-risk files | [`CODEOWNERS`](../../../../../.github/CODEOWNERS), replacing its paths and owners with yours |
| 6 | 🔑 Secret scan | [`pr_governance.yml`](../../../../../.github/workflows/pr_governance.yml) with only its `secrets` job, [`git_validate_secret_scan.sh`](../../../../../src/sh/git/git_validate_secret_scan.sh), [`shell_utils.sh`](../../../../../src/sh/shell_utils.sh), [`.gitleaks.toml`](../../../../../.gitleaks.toml) and the gitleaks entry in [`.pre-commit-config.yaml`](../../../../../.pre-commit-config.yaml) |
| 7 | 🧱 Security checks on Python code | Add `S`, Ruff's security checks, to `select` in your [Ruff settings](../../../../../pyproject.toml), then run Ruff on each PR. The `code_security` rule comes with Install |
| 8 | 🩺 Package vulnerability scan | [`pip_audit.yml`](../../../../../.github/workflows/pip_audit.yml), with `pip-audit` pinned in your `requirements.txt` |
| 13 | 🔁 Limits on unattended runs | [`test_claude_run_limits.py`](../../../../../tests/src/test_claude_run_limits.py), with `FOLDERS` set to your script folders, plus [`_paths.py`](../../../../../tests/_paths.py) and [`_problems.py`](../../../../../tests/_problems.py). Delete `test_both_kinds_of_call_are_found` unless both shell and Python scripts of yours start Claude. It needs `pyyaml`, and `tests` on pytest's `pythonpath`. The two rules come with Install |

Ranks 7 and 8 only cover Python, so use your own language's tools elsewhere. Skip rank 13 if no script of yours starts Claude.
