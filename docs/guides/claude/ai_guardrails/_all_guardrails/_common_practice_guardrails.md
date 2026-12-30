# 🌍 Common Practice Guardrails

**Purpose:** what to add to any repo where AI writes code, starting with the minimum.

## 1️⃣ Level 1: Minimum for Every Repo

Put these 8 in place first.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 1 | 🚧 **Block merging until checks pass** | GitHub won't let anyone merge a PR until the checks you choose, such as your tests, have passed. It also stops anyone pushing straight to `main`. | Broken code reaching `main` | [GitHub setting](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) |
| 2 | 🤖 **Ask Claude to review each PR** | You type `/git-review-pr` and the PR number in Claude Code. Claude reads the changes, scores them and lists what to fix, then posts that on the PR once you agree. | Quality and security problems going unnoticed | [Claude skill](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) |
| 3 | 🔑 **Scan each PR for secrets** | GitHub searches every PR's commits for passwords and API keys, and fails the PR if it finds one. | Passwords and API keys being merged | [CI/CD job](../../../../../src/sh/git/git_validate_secret_scan.sh) |
| 4 | 🧱 **Scan code for security mistakes** | A free tool called Ruff reads your Python code on each PR, and fails the PR if it finds a known risky pattern. | Common mistakes, such as unsafe database queries | [CI/CD job](../../../../../pyproject.toml) |
| 5 | 🔄 **Make Claude agree a plan first** | Claude is told to write a plan and wait for your approval before it starts coding. | Claude building something you haven't agreed to | [Claude instructions](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md), which it could miss |
| 6 | 🚦 **Make Claude ask before big changes** | Claude is told to explain its approach and wait for your go-ahead before changing several files, and to show you anything it writes for others, such as an email, before sending it. | Claude changing files, or contacting people, without asking | [Claude instructions](../../../../../src/claude/rules/always_on/01_standards/behaviour.md), which it could miss |
| 7 | ⛔ **Block risky files and commands** | Claude Code stops Claude when it tries to open password files, print login tokens or force-delete folders. It covers the common ways of doing each, not every one. | Leaked passwords and lost files | [Claude Code setting](../../../../../src/sh/claude_install_config/settings.json.j2) |
| 8 | 🔐 **Give Claude security instructions** | Claude is told never to save or show passwords, and to ignore commands hidden in web pages or documents. | Claude leaking secrets, or being tricked by a web page | [Claude instructions](../../../../../src/claude/rules/always_on/01_standards/security.md), which it could miss |

## 2️⃣ Level 2: Commonly Added Next

Add these 5 once people use Claude in the repo regularly.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 9 | ✅ **Make Claude run the tests before it finishes** | When Claude tries to finish without passing your tests, a script sends it back to run them. After 3 attempts it lets Claude finish and warns you. | Claude saying work is done when the tests failed or never ran | [Claude hook](../../../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh), a script that runs as Claude works |
| 10 | 👓 **Use a reviewer that can't edit code** | When you ask for a review, as in number 2, a separate Claude does it. It can read files but not change them. | The reviewer changing the code it's judging | [Claude agent](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) |
| 11 | 🩺 **Scan packages for known security holes** | GitHub checks the Python packages you use every week, and on any PR that changes them. It reports a problem but doesn't block the merge. | Unsafe packages going unnoticed | [CI/CD job](../../../../../.github/workflows/pip_audit.yml) |
| 12 | ✂️ **Make Claude stick to what you asked for** | Claude is told to write the least code that solves the problem, and to leave unrelated code alone. | Extra features and needless complexity | [Claude instructions](../../../../../src/claude/CLAUDE.md), which it could miss |
| 13 | 🌿 **Give Claude safe Git habits** | Claude is told to work in its own copy of the repo when others are using it, and to check a branch is merged before deleting it. | Lost branches, and unrelated changes getting mixed together | [Claude instructions](../../../../../src/claude/rules/on_demand/01_standards/git.md), which it could miss |

## 3️⃣ Level 3: For Specific Situations

Add only the ones you need:

- 👤 **Number 14:** several people or teams own parts of the repo.
- 🔁 **Number 15:** your scripts start Claude.
- 🎟️ **Number 16:** you're changing what Claude is allowed to do.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 14 | 👤 **Name an owner for each high-risk file** | You list who owns which files, and GitHub asks them to review any PR that changes one. The PR can still merge without them unless you require it. | Changes to important files going unnoticed | [GitHub file](../../../../../.github/CODEOWNERS) |
| 15 | 🔁 **Limit scripts that start Claude** | A test fails if any of your scripts starts Claude without a limit on how many steps it takes or how long it runs. | Claude running for hours, or overspending, with nobody watching | [Test](../../../../../tests/src/test_claude_run_limits.py), run by your CI/CD |
| 16 | 🎟️ **Give Claude the fewest permissions** | When you ask Claude which actions to allow without asking you, it's told to suggest only safe ones, such as reading files. | Claude being allowed to do more than it needs | [Claude instructions](../../../../../src/claude/rules/on_demand/01_standards/claude_config/permission_recommendations.md), which it could miss |
