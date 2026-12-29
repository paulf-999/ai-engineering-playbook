# 🛡️ AI Guardrails

**Purpose:** what keeps AI-written code in this repo simple and easy to review, how firmly, and what still gets through.

## 🧭 What They Are

Claude Code is an AI assistant that edits files, runs commands and publishes changes. It can write more code than a task needs, until nobody understands it well enough to maintain it.

A guardrail is a check, setting or rule that stops, discourages or flags problems like that. None catches everything, so this repo layers several.

## 🔝 The Main Guardrails

They fall into three themes. 🧱 **Enforced** blocks the action, 📣 **Reported** flags it without blocking, and 📖 **Advisory** only gives Claude an instruction. Of those below, only the 20-file limit blocks a merge.

### 🎈 Stopping Over-Engineering

- ✂️ **Write the Minimum:** [`CLAUDE.md`](../../../src/claude/CLAUDE.md) tells Claude to write only the code a task needs, with no unrequested options (📖 Advisory).
- 🧰 **Match the Fix to the Problem:** [a rule](../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) has Claude weigh a new tool's cost, and try settings before code (📖 Advisory).
- 🎈 **Flag Bloated Rewrites:** [a check](../../../src/sh/git/git_validate_pr_growth.sh) fails if a PR rewrites a file and adds over twice the lines it removes, unless the PR says why (📣 Reported).
- 🧹 **Flag Unneeded Additions:** [an AI review](../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md), when you ask for one, points out anything the task didn't need (📣 Reported).

### 🔀 On Every PR

- 🚥 **Record the Risk:** [a check](../../../src/sh/git/git_validate_risk_level.sh) fails if the PR doesn't state one risk level (📣 Reported).
- 📏 **Keep PRs Small:** a check fails at [over 200 changed lines](../../../src/sh/git/git_validate_num_line_changes.sh) (📣 Reported), and [over 20 files](../../../src/sh/git/git_validate_num_file_changes.sh) blocks the merge (🧱 Enforced).
  - **Exception:** the `oversized-pr` label lets a one-off bulk change through.

### 🗂️ Across the Repo

- 📚 **Record Decisions:** [architecture decision records (ADRs)](../../decisions/adr/README.md) sit beside the code, each with a risk level. A check fails a high-risk PR that neither links one nor says why not (📣 Reported).
- 👤 **Flag High-Risk Paths:** [`CODEOWNERS`](../../../.github/CODEOWNERS) names who owns them, though their approval isn't required (📣 Reported).
- 🚧 **Limit What's in Flight:** [a check](../../../src/sh/git/git_validate_open_prs.sh) fails when an author has over six PRs ready for review (📣 Reported).

`CLAUDE.md`, the rule and the AI review work only once you've [installed this setup](../getting_started.md). The rest run on GitHub, with nothing to install.

## 🚦 How Firm They Are

Every guardrail has one of four strengths:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | A long plan that a second Claude scores too low is sent back up to twice, then shown to you |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines fails a check, but can still merge |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to get your go-ahead before a big change |

## 🕳️ What They Don't Stop

These are the main gaps, so don't rely on the guardrails alone:

- 🎈 **Over-Engineering:** the check on bloated rewrites ignores new files.
- 🚦 **Failed Checks:** a PR can merge while the checks marked 📣 Reported are failing.
- 🙋 **Human Review:** a PR can be merged without a person reading it.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | Each rated guardrail and how well it works, including those against leaked secrets, deleted folders and unapproved plans |
| 🔧 [Guardrails that need work](ai_guardrails/_needs_work.md) | The ones rated as needing a change, with a suggestion for each |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, in detail |
