# 🌍 Common Practice Guardrails

**Purpose:** what to add to any repo where AI writes code, starting with the minimum. Each uses a standard tool, a built-in feature or a few lines of instructions.

## 1️⃣ Minimum for Every Repo

Put these 7 in place first.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 1 | 🚧 **Block merging until checks pass** | • GitHub blocks a merge until the checks you choose pass, such as your tests<br>• It also blocks pushing straight to `main` | • Broken code reaching `main`<br>• Changes skipping the checks | GitHub setting<br>[This repo's version](../../../../target_architecture/architecture/_budget_and_guards.md#-github-settings) |
| 2 | 🤖 **Get an AI review of each PR** | • You run Claude Code's built-in `/code-review` command, or a skill of your own<br>• Claude reads the changes and lists what to fix | • Bugs going unnoticed<br>• Security problems going unnoticed | Claude skill<br>[This repo's version](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) |
| 3 | 🔑 **Scan each PR for secrets** | • A CI/CD job runs gitleaks, a free tool, on every PR's commits<br>• The check fails if it finds a password or API key | • Passwords being merged<br>• API keys being merged | CI/CD job<br>[This repo's version](../../../../../.github/workflows/pr_governance.yml) |
| 4 | 🧱 **Scan code for security mistakes** | • A CI/CD job runs a free code checker on every PR, such as Ruff for Python with its security checks switched on<br>• The check fails if it finds a known risky pattern | • Unsafe database queries<br>• Passwords written into code | CI/CD job<br>[This repo's version](../../../../../.github/workflows/ci.yml) |
| 5 | 🔄 **Agree a plan before coding** | • You switch on plan mode, which is built into Claude Code<br>• While it's on, Claude writes a plan and can't edit files until you approve it | • Claude building something you haven't agreed to | Claude Code feature<br>[This repo's version](../../../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md), an instruction Claude could miss |
| 6 | ⛔ **Block risky files and commands** | • You list what Claude can't do, such as opening password files or force-deleting folders<br>• Claude Code stops it when it tries them in the usual ways, though a script could still get past | • Leaked passwords<br>• Lost files | Claude Code setting<br>[This repo's version](../../../../../src/sh/claude_install_config/settings.json.j2) |
| 7 | 🔐 **Give Claude security instructions** | • You tell Claude never to save or show passwords<br>• You tell it to ignore commands hidden in web pages or documents<br>• It's only told, so it could miss one | • Claude leaking secrets<br>• Claude being tricked by a web page | Claude instructions<br>[This repo's version](../../../../../src/claude/rules/always_on/01_standards/security.md) |

## 2️⃣ Add When You Need Them

- 🩺 **Number 8:** your code uses open-source packages.
- ✂️ **Number 9:** Claude keeps adding more than you asked for.
- 👤 **Number 10:** several people or teams own parts of the repo.

| # | Guardrail | What it does | Problem it prevents | Where it runs |
|---|---|---|---|---|
| 8 | 🩺 **Scan packages for known security holes** | • A CI/CD job checks your packages with a free tool, such as pip-audit for Python<br>• It runs every week, and on any PR that changes them | • Unsafe packages going unnoticed | CI/CD job<br>[This repo's version](../../../../../.github/workflows/pip_audit.yml) |
| 9 | ✂️ **Tell Claude to stick to what you asked for** | • You tell Claude to write the least code that solves the problem<br>• You tell it to leave unrelated code alone<br>• It's only told, so it could miss one | • Extra features nobody asked for<br>• Needless complexity | Claude instructions<br>[This repo's version](../../../../../src/claude/CLAUDE.md) |
| 10 | 👤 **Name an owner for each high-risk file** | • You list who owns which files<br>• GitHub asks the owner to review any PR that changes one | • Changes to important files going unnoticed | GitHub file<br>[This repo's version](../../../../../.github/CODEOWNERS) |
