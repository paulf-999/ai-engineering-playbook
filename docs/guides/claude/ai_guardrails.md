# 🛡️ AI Guardrails

**Purpose:** what stops an AI assistant from doing harm in this repo, how firmly, and what still gets through.

## 🧭 What They Are

Claude Code is an AI assistant that edits files, runs commands and publishes changes, so it can also delete files or leak a password by mistake.

A guardrail is a check, setting or rule that stops, discourages or flags a mistake like that. None catches everything, so this repo layers several.

## 🔝 The Main Guardrails

These matter most. 🧱 **Enforced** blocks the action, 🔔 **Reminder** blocks it once or twice, then lets it through, and 📖 **Advisory** only asks Claude not to do it. Some need installing first, as listed below the table.

| What it stops | The main guardrail | How firm |
|---|---|---|
| 🔑 **Leaking Secrets** | Claude can't open `.env` or key files directly, and GitHub rejects pushes containing known types of secret | 🧱 Enforced |
| 🗑️ **Deleting Folders** | Common forms of `rm -rf` are blocked | 🧱 Enforced |
| 🗺️ **Building the Wrong Thing** | Claude's plan for a change must say why and what will change, if it's 15 lines or more | 🧱 Enforced |
| 🔍 **Unclear Plans** | A second Claude scores a plan that long, and sends a weak one back, before you see it | 🔔 Reminder |
| ✅ **Calling Broken Work Done** | Claude is sent back once if the repo's checks, such as its tests, failed or didn't run after its last edit | 🔔 Reminder |
| 🔀 **Breaking `main`** | Changes need a PR that passes tests and lint, with at most 20 files unless labelled `oversized-pr` | 🧱 Enforced |
| 📨 **Sending Things You Haven't Seen** | A rule tells Claude to show you emails and PR comments first | 📖 Advisory |
| 🌙 **Overreaching While Unattended** | A nightly job that drafts new rules can edit only rule files, and only opens draft PRs | 🧱 Enforced |

### 📥 Which Ones Need Installing

Some work only once you've [installed this setup](../getting_started.md), either for all your projects or for one repo:

- ✅ **Nothing to Install:** GitHub's checks on pushes and PRs, and the nightly job's limits, which are built into its script.
- 📦 **Either Install:** the blocked files and commands, both plan checks, and the rule about showing you messages first.
- 🔁 **Calling Broken Work Done:** the check that sends Claude back is included when you install for all projects with `make install`. For one repo, add `HOOKS=1`, as in `make install PROJECT=<path to repo> HOOKS=1`.

## 🚦 How Firm They Are

Every guardrail has one of four strengths, the three above plus **Reported**:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | A plan the second Claude scores too low is sent back up to twice, then shown to you |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines fails a check, but can still merge |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to get your go-ahead before a big change |

## 🕳️ What They Don't Stop

These are the main gaps, so don't rely on the guardrails alone:

- 🔑 **Passwords in Files:** a script Claude runs can still read a `.env` file.
- 📨 **Sending Messages:** Claude is told to ask first, but nothing stops it sending.
- 🗑️ **Deleting Folders:** rarer spellings of `rm -rf` still work, as does a script that deletes.
- 🙋 **Human Review:** a PR can be merged without a person reading it.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | Every guardrail, with what it stops, where it's set up and how well it works |
| 🔧 [Guardrails that need work](ai_guardrails/_needs_work.md) | The ones rated as needing a change, with a suggestion for each |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, in detail |
