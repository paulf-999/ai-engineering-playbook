# 🌍 Common Practice Guardrails

**Purpose:** the checks and instructions every repo with AI-written code should have at a minimum, then what to add as your needs grow, as part of [All Guardrails](../_all_guardrails.md).

Work through the levels in order, and stop when your repo has what it needs. The [steps for adding them](#-how-to-add-them) follow the tables, which use these terms:

- 🧩 **Guardrail:** under each name is the file or setting behind it. A rule is text Claude is asked to follow, a skill is a step-by-step guide for one job, an agent is a helper Claude with limited tools, a hook is a script that runs as Claude works, and a check is a test GitHub runs.
- 💪 **Strength:** Enforced blocks the problem, Reminder sends Claude back up to 3 times and then lets it carry on, Reported flags it on a PR that can still merge, and Advisory is an instruction Claude could miss.

## 1️⃣ Level 1: Minimum for Every Repo

Any repo where AI writes code should have these 8 in place first.

| # | Theme | Guardrail | What it stops | Strength | How to add it |
|---|---|---|---|---|---|
| 1 | 🧪 Tested | 🚧 **Key checks must pass before merging**<br>[GitHub's merge settings](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) | Merging while a required check fails, such as the tests or secret scan, and pushing straight to `main` | Enforced | Switch on |
| 2 | 👓 Reviewed | 🤖 **AI code review**<br>[`git-review-pr`](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) skill | Quality and security problems going unnoticed | Advisory | Install |
| 3 | 🔐 Secure | 🔑 **Secret scan**<br>[`git_validate_secret_scan`](../../../../../src/sh/git/git_validate_secret_scan.sh) check, using [gitleaks](../../../../../.gitleaks.toml), which also [runs on each commit](../../../../../.pre-commit-config.yaml) | Passwords and API keys being merged | Enforced | Copy |
| 4 | 🔐 Secure | 🧱 **Security checks on code**<br>[Ruff](../../../../../pyproject.toml), a code checker, plus the [`code_security`](../../../../../src/claude/rules/path_scoped/01_standards/code_security.md) rule | Common mistakes, such as unsafe database queries | Enforced | Copy |
| 5 | 🗺️ Planned | 🔄 **Plan agreed before coding**<br>[`ai_sdlc_workflow`](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) rule | Claude building something you haven't agreed to | Advisory | Install |
| 6 | 🗺️ Planned | 🚦 **Go-ahead before big changes**<br>[`behaviour`](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) rule | Claude changing many files, or sending messages, without asking | Advisory | Install |
| 7 | 🗝️ Access | ⛔ **Blocked files and commands**<br>[Claude Code settings](../../../../../src/sh/claude_install_config/settings.json.j2) | Claude opening password files, printing login tokens or force-deleting folders | Enforced | Install |
| 8 | 🗝️ Access | 🔐 **Security instructions**<br>[`security`](../../../../../src/claude/rules/always_on/01_standards/security.md) rule | Claude leaking secrets, or obeying commands hidden in a web page | Advisory | Install |

## 2️⃣ Level 2: Commonly Added Next

Add these 5 once people use Claude in the repo regularly.

| # | Theme | Guardrail | What it stops | Strength | How to add it |
|---|---|---|---|---|---|
| 9 | 🧪 Tested | ✅ **Claude is sent back if the tests haven't passed**<br>[`hook_enforcement_done_checks`](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) hook | Claude saying work is done when the tests failed or never ran | Reminder | Install |
| 10 | 👓 Reviewed | 👓 **AI reviewer that can't edit code**<br>[`code-reviewer`](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) agent | The reviewer changing the code it's judging | Enforced | Install |
| 11 | 🔐 Secure | 🩺 **Package vulnerability scan**<br>[`pip_audit`](../../../../../.github/workflows/pip_audit.yml) check | Python packages with known security holes going unnoticed | Reported | Copy |
| 12 | 🗺️ Planned | ✂️ **Only the code you asked for**<br>[`CLAUDE.md`](../../../../../src/claude/CLAUDE.md) instructions | Extra features and needless complexity | Advisory | Install |
| 13 | 🗺️ Planned | 🌿 **Safe Git habits**<br>[`git`](../../../../../src/claude/rules/on_demand/01_standards/git.md) rule | Lost branches, and unrelated changes getting mixed together | Advisory | Install |

## 3️⃣ Level 3: For Specific Situations

Add each of these only if you need it: 14 when several people or teams own parts of the repo, 15 when scripts start Claude, and 16 when you change what Claude is allowed to do.

| # | Theme | Guardrail | What it stops | Strength | How to add it |
|---|---|---|---|---|---|
| 14 | 👓 Reviewed | 👤 **Named owners for high-risk files**<br>[`CODEOWNERS`](../../../../../.github/CODEOWNERS) file | Changes to those files going unnoticed | Reported | Copy |
| 15 | 🗺️ Planned | 🔁 **Limits on unattended runs**<br>[`test_claude_run_limits`](../../../../../tests/src/test_claude_run_limits.py) check, plus rules on [loops](../../../../../src/claude/rules/on_demand/01_standards/conduct/claude_loops_and_batches.md) and [turns](../../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_turn_limits.md) | Scripts that start Claude with no limit on turns or time, so it could loop or overspend | Enforced | Copy |
| 16 | 🗝️ Access | 🎟️ **Fewest permissions needed**<br>[`permission_recommendations`](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md) rule | Claude being allowed to do more than a task needs | Advisory | Install |

## 🏠 What Comes Next

Teams that want more can add the [bespoke guardrails](_bespoke_guardrails.md), which are this repo's own ideas. Some of them already come with the install below, so agree them with your team first.

## 🚚 How to Add Them

The last column of each table above uses one of these labels:

| Label | What to do | Numbers |
|---|---|---|
| 📦 **Install** | Install `jq` first, or numbers 7 and 9 are skipped. Everyone using Claude in the repo needs it too, or number 9 is skipped and Claude can't submit a plan. From a clone of this repo, run `make install PROJECT=<path to your repo> HOOKS=1`, then commit your repo's `.claude/` folder | 2, 5 to 10, 12, 13, 16 |
| 📋 **Copy** | Copy the [files listed at the end](#-files-to-copy) | 3, 4, 11, 14, 15 |
| ⚙️ **Switch on** | Ask an admin of your GitHub repo to require PRs and passing checks on `main` | 1 |

- 🛟 **Existing Files:** the install only writes to `.claude/`, and backs up any file it replaces. The [getting-started guide](../../../getting_started.md) covers what changes and how to undo it.
- 🎁 **The Install Isn't Split by Level:** it adds all 10 guardrails marked Install at once, along with some [bespoke guardrails](_bespoke_guardrails.md), such as the plan checks, and [dbt and Airflow rules](../../../getting_started.md#-what-the-rules-assume) that follow one team's conventions. It has no option to leave these out, so tell your team before you run it.
- 🤖 **Number 2 Is Run by Hand:** type `/git-review-pr <PR number>` in Claude Code to review a PR.
- ✅ **Number 9 Needs a Line from You:** in the `CLAUDE.md` at the top of your repo, add a "Done means" line with your test commands in backticks, each of two or more words, such as `make test`, since one-word commands are ignored. See how [this repo](../../../../../CLAUDE.md) does it. `HOOKS=1` is what installs this guardrail.
- 🚧 **Number 1 Makes Checks Count:** a copied check marked Enforced only blocks a merge once GitHub requires it, so add your own test job and those checks to the required list. Leave out number 11, which doesn't run on every PR, so requiring it would leave PRs that don't run it waiting.

## 📋 Files to Copy

Keep each file at the same path as in this repo, since they refer to each other:

| # | Guardrail | What to copy |
|---|---|---|
| 3 | 🔑 Secret scan | [`pr_governance.yml`](../../../../../.github/workflows/pr_governance.yml) with only its `secrets` job, [`git_validate_secret_scan.sh`](../../../../../src/sh/git/git_validate_secret_scan.sh), [`shell_utils.sh`](../../../../../src/sh/shell_utils.sh), [`.gitleaks.toml`](../../../../../.gitleaks.toml) and the gitleaks entry in [`.pre-commit-config.yaml`](../../../../../.pre-commit-config.yaml). In a private repo, delete the job's `persist-credentials: false` line, or it can't fetch the PR. The scan starts with PRs opened or updated after these files reach `main`. Each person also runs `pre-commit install` once, to scan their own commits |
| 4 | 🧱 Security checks on code | Add `S`, Ruff's security checks, to `select` in your [Ruff settings](../../../../../pyproject.toml), and ignore `S101` for your tests, or every `assert` in them fails. Then run Ruff on each PR, as the `lint` job in [`ci.yml`](../../../../../.github/workflows/ci.yml) does. The `code_security` rule comes with Install |
| 11 | 🩺 Package vulnerability scan | [`pip_audit.yml`](../../../../../.github/workflows/pip_audit.yml), with `pip-audit` pinned in your `requirements.txt` |
| 14 | 👤 Named owners for high-risk files | [`CODEOWNERS`](../../../../../.github/CODEOWNERS), replacing its paths and owners with yours |
| 15 | 🔁 Limits on unattended runs | [`test_claude_run_limits.py`](../../../../../tests/src/test_claude_run_limits.py), with `FOLDERS` set to your script folders, plus [`_paths.py`](../../../../../tests/_paths.py) and [`_problems.py`](../../../../../tests/_problems.py). Delete `test_both_kinds_of_call_are_found` unless both shell and Python scripts of yours start Claude. It needs `pyyaml`, and `tests` on pytest's `pythonpath`. The two rules come with Install |

Numbers 4 and 11 only cover Python, so use your own language's tools elsewhere.
