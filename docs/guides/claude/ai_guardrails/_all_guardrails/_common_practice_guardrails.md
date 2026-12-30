# 🌍 Common Practice Guardrails

**Purpose:** what to add to any repo where AI writes code, starting with the minimum.

## 1️⃣ Level 1: Minimum for Every Repo

Put these 8 in place first.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 1 | 🚧 **Block merging until checks pass** | • GitHub blocks a merge until the checks you choose pass, such as your tests<br>• It also blocks pushing straight to `main` | • Broken code reaching `main`<br>• Changes skipping the checks | [GitHub setting](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) |
| 2 | 🤖 **Ask Claude to review each PR** | • You type `/git-review-pr` and the PR number in Claude Code<br>• Claude scores the changes and lists what to fix<br>• It posts the review on the PR once you agree | • Quality problems going unnoticed<br>• Security problems going unnoticed | [Claude skill](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) |
| 3 | 🔑 **Scan each PR for secrets** | • GitHub searches every PR's commits for passwords and API keys<br>• The PR fails if it finds one | • Passwords being merged<br>• API keys being merged | [CI/CD job](../../../../../src/sh/git/git_validate_secret_scan.sh) |
| 4 | 🧱 **Scan code for security mistakes** | • Ruff, a free tool, reads your Python code on each PR<br>• The PR fails if it finds a known risky pattern | • Unsafe database queries<br>• Passwords written into code | [CI/CD job](../../../../../pyproject.toml) |
| 5 | 🔄 **Make Claude agree a plan first** | • Claude is told to write a plan first<br>• It waits for your approval before coding | • Claude building something you haven't agreed to | [Claude instructions](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md), which it could miss |
| 6 | 🚦 **Make Claude ask before big changes** | • Claude is told to explain any change to several files, then wait for your go-ahead<br>• It shows you anything written for others, such as an email, before sending it | • Claude changing many files without asking<br>• Claude contacting people without asking | [Claude instructions](../../../../../src/claude/rules/always_on/01_standards/behaviour.md), which it could miss |
| 7 | ⛔ **Block risky files and commands** | • Claude Code stops Claude opening password files, printing login tokens or force-deleting folders<br>• It covers the common ways of doing each, not every one | • Leaked passwords<br>• Lost files | [Claude Code setting](../../../../../src/sh/claude_install_config/settings.json.j2) |
| 8 | 🔐 **Give Claude security instructions** | • Claude is told never to save or show passwords<br>• It's told to ignore commands hidden in web pages or documents | • Claude leaking secrets<br>• Claude being tricked by a web page | [Claude instructions](../../../../../src/claude/rules/always_on/01_standards/security.md), which it could miss |

## 2️⃣ Level 2: Commonly Added Next

Add these 5 once people use Claude in the repo regularly.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 9 | ✅ **Make Claude run the tests before it finishes** | • A script sends Claude back if it tries to finish before your tests pass<br>• After 3 attempts, Claude can finish and you get a warning | • Claude saying work is done when the tests failed<br>• Tests never being run | [Claude hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh), a script that runs as Claude works |
| 10 | 👓 **Use a reviewer that can't edit code** | • A separate Claude does the review when you ask for one, as in number 2<br>• It can read files but not change them | • The reviewer changing the code it's judging | [Claude agent](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) |
| 11 | 🩺 **Scan packages for known security holes** | • GitHub checks your Python packages every week, and on any PR that changes them<br>• It reports a problem but doesn't block the merge | • Unsafe packages going unnoticed | [CI/CD job](../../../../../.github/workflows/pip_audit.yml) |
| 12 | ✂️ **Make Claude stick to what you asked for** | • Claude is told to write the least code that solves the problem<br>• It's told to leave unrelated code alone | • Extra features nobody asked for<br>• Needless complexity | [Claude instructions](../../../../../src/claude/CLAUDE.md), which it could miss |
| 13 | 🌿 **Give Claude safe Git habits** | • Claude is told to work in its own copy of the repo when others are using it<br>• It checks a branch is merged before deleting it | • Lost branches<br>• Unrelated changes getting mixed together | [Claude instructions](../../../../../src/claude/rules/on_demand/01_standards/git.md), which it could miss |

## 3️⃣ Level 3: For Specific Situations

Add only the ones you need:

- 👤 **Number 14:** several people or teams own parts of the repo.
- 🔁 **Number 15:** your scripts start Claude.
- 🎟️ **Number 16:** you're changing what Claude is allowed to do.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 14 | 👤 **Name an owner for each high-risk file** | • You list who owns which files<br>• GitHub asks the owner to review any PR that changes one<br>• The PR can still merge without them, unless you require it | • Changes to important files going unnoticed | [GitHub file](../../../../../.github/CODEOWNERS) |
| 15 | 🔁 **Limit scripts that start Claude** | • A test fails if a script starts Claude with no limit on its steps or running time | • Claude running for hours with nobody watching<br>• Overspending | [Test](../../../../../tests/src/test_claude_run_limits.py), run by your CI/CD |
| 16 | 🎟️ **Give Claude the fewest permissions** | • You ask Claude which actions to allow without asking you<br>• It's told to suggest only safe ones, such as reading files | • Claude being allowed to do more than it needs | [Claude instructions](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md), which it could miss |
