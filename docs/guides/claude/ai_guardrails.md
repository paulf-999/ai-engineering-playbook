# 🛡️ AI Guardrails

**Purpose:** what stops an AI assistant from over-complicating code or doing harm in this repo, how firmly, and what still gets through.

## 🧭 What They Are

Claude Code is an AI assistant that edits files, runs commands and publishes changes, so it can also delete files or leak a password by mistake. It can also write more code than a task needs, until nobody understands it well enough to maintain it.

A guardrail is a check, setting or rule that stops, discourages or flags problems like these. None catches everything, so this repo layers several.

## 🔝 The Main Guardrails

These matter most. 🧱 **Enforced** blocks the action, 🔔 **Reminder** blocks it once or twice, then lets it through, 📣 **Reported** flags it without blocking, and 📖 **Advisory** only gives an instruction. Some need installing first, as listed below the tables.

### 🎈 Stopping Over-Engineering

These keep AI-written code small enough to understand and maintain. Of these nine, only the 20-file limit in row 5 blocks a merge, while the rest flag a problem or advise:

| # | What it stops | The main guardrail | How firm |
|---|---|---|---|
| 1 | 🎈 **Bloated Rewrites** | [A check](../../../src/sh/git/git_validate_pr_growth.sh) fails if a PR rewrites a file and adds over twice the lines it removes, unless the PR says why | 📣 Reported |
| 2 | ✂️ **Code Nobody Asked For** | [`CLAUDE.md`](../../../src/claude/CLAUDE.md) tells Claude to write the minimum code, with no unrequested options | 📖 Advisory |
| 3 | 🧰 **Heavy Fixes for Small Problems** | [A rule](../../../src/claude/rules/on_demand/01_standards/conduct/proportionality_test.md) has Claude weigh a new tool's cost, and try settings before code | 📖 Advisory |
| 4 | 🧹 **Unneeded Additions** | [An AI review](../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) of the PR flags anything the task didn't need | 📣 Reported |
| 5 | 📏 **PRs Too Big to Review** | [Over 200 changed lines](../../../src/sh/git/git_validate_num_line_changes.sh) fails a check, and [over 20 files](../../../src/sh/git/git_validate_num_file_changes.sh) blocks the merge, unless labelled `oversized-pr` | 📣 Reported, then 🧱 Enforced |
| 6 | 🚧 **Too Many PRs at Once** | [A check](../../../src/sh/git/git_validate_open_prs.sh) fails when an author has over six PRs ready for review | 📣 Reported |
| 7 | 🚥 **Unstated Risk** | [A check](../../../src/sh/git/git_validate_risk_level.sh) fails if the PR doesn't state one risk level | 📣 Reported |
| 8 | 📚 **Forgotten Decisions** | [The PR template](../../../.github/pull_request_template.md) asks about an [architecture decision record (ADR)](../../decisions/adr/README.md), and [a check](../../../src/sh/git/git_validate_risk_level.sh) fails high-risk PRs that neither link one nor say why not | 📣 Reported |
| 9 | 👤 **Unnoticed High-Risk Changes** | [`CODEOWNERS`](../../../.github/CODEOWNERS) shows who owns high-risk files, but their approval isn't required | 📣 Reported |

### 🔒 Preventing Harm

These stop Claude leaking, deleting or breaking things, or acting without you:

| # | What it stops | The main guardrail | How firm |
|---|---|---|---|
| 10 | 🔑 **Leaking Secrets** | Claude can't open `.env` or key files directly, and GitHub rejects pushes containing known types of secret | 🧱 Enforced |
| 11 | 🗑️ **Deleting Folders** | Common forms of `rm -rf` are blocked | 🧱 Enforced |
| 12 | 🗺️ **Building the Wrong Thing** | Claude's plan for a change must say why and what will change, if it's 15 lines or more | 🧱 Enforced |
| 13 | 🔍 **Unclear Plans** | A second Claude scores a plan that long, and sends a weak one back, before you see it | 🔔 Reminder |
| 14 | ✅ **Calling Broken Work Done** | Claude is sent back once if the repo's checks, such as its tests, failed or didn't run after its last edit | 🔔 Reminder |
| 15 | 🔀 **Breaking `main`** | Changes need a PR that passes tests and lint | 🧱 Enforced |
| 16 | 📨 **Sending Things You Haven't Seen** | A rule tells Claude to show you emails and PR comments first | 📖 Advisory |
| 17 | 🌙 **Overreaching While Unattended** | A nightly job that drafts new rules can edit only rule files, and only opens draft PRs | 🧱 Enforced |

### 📥 Which Ones Need Installing

Some work only once you've [installed this setup](../getting_started.md), either for all your projects or for one repo:

- ✅ **Nothing to Install:** GitHub's checks on pushes and PRs, the PR template, `CODEOWNERS`, and the nightly job's limits, which are built into its script.
- 📦 **Either Install:** `CLAUDE.md`, the AI review, the blocked files and commands, both plan checks, and the rules on heavy fixes and showing you messages first.
- 🔁 **Calling Broken Work Done:** the check that sends Claude back is included when you install for all projects with `make install`. For one repo, add `HOOKS=1`, as in `make install PROJECT=<path to repo> HOOKS=1`.

## 🚦 How Firm They Are

Every guardrail has one of four strengths:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | A plan the second Claude scores too low is sent back up to twice, then shown to you |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines fails a check, but can still merge |
| 📖 **Advisory** | Tells Claude or a PR's author what to do, with nothing to make them | A rule asks Claude to get your go-ahead before a big change |

## 🕳️ What They Don't Stop

These are the main gaps, so don't rely on the guardrails alone:

- 🎈 **Over-Engineering:** the check on bloated rewrites ignores new files, and a PR that fails it can still merge.
- 🔑 **Passwords in Files:** a script Claude runs can still read a `.env` file.
- 📨 **Sending Messages:** Claude is told to ask first, but nothing stops it sending.
- 🗑️ **Deleting Folders:** rarer spellings of `rm -rf` still work, as does a script that deletes.
- 🙋 **Human Review:** a PR can be merged without a person reading it.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | Each rated guardrail, with what it stops, where it's set up and how well it works |
| 🔧 [Guardrails that need work](ai_guardrails/_needs_work.md) | The ones rated as needing a change, with a suggestion for each |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, in detail |
