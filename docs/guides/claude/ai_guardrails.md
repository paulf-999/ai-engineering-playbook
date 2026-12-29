# 🛡️ AI Guardrails

**Purpose:** what stops an AI assistant from doing harm in this repo, how firmly, and what still gets through.

## 🧭 What They Are

Claude Code can edit files, run commands and publish changes, so it can also make mistakes, such as deleting files or leaking a password. A guardrail is a check, setting or rule that stops, discourages or flags one. No single guardrail catches everything, so this repo layers several.

## 🔝 The Main Guardrails

The ones that matter most, by what they stop Claude doing. The next section explains how firm each one is:

| What it stops | The main guardrail | How firm |
|---|---|---|
| 🔑 **Leaking Secrets** | Claude can't open `.env` or key files directly, and GitHub rejects pushes containing known types of secret | 🧱 Enforced |
| 🗑️ **Deleting Folders** | Common forms of `rm -rf` are blocked | 🧱 Enforced |
| 🗺️ **Building the Wrong Thing** | A long plan must say why and what will change, and a second Claude reviews it before you see it | 🧱 Enforced, then 🔔 Reminder |
| ✅ **Calling Broken Work Done** | Claude is sent back once if, since its last edit, it ran none of the repo's checks or one failed | 🔔 Reminder |
| 🔀 **Breaking `main`** | Changes need a PR with tests and lint passing, and at most 20 files unless it's labelled `oversized-pr` | 🧱 Enforced |
| 📨 **Sending Things You Haven't Seen** | A rule tells Claude to show you first | 📖 Advisory |
| 🌙 **Overreaching While Unattended** | A nightly job that drafts new rules can edit only rule files, and only opens draft PRs | 🧱 Enforced |

The blocked files and commands, the plan checks and the check that sends Claude back apply only once you've [installed this setup](../getting_started.md) with `make install`. Installing it into a single repo leaves out that last check unless you add `HOOKS=1`.

## 🚦 How Firm They Are

Some guardrails block an action, while others only ask Claude not to do it:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | Claude is sent back once if it changed files and then ran none of the repo's checks, such as its tests |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines gets a failed check, but can still merge |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to show you an email or PR comment before sending it |

## 🕳️ What They Don't Stop

These are the main gaps, so don't rely on the guardrails alone:

- 🔑 **Passwords in Files:** Claude can't open a `.env` file directly, but a script it runs still can.
- 📨 **Sending and Deleting:** Claude is only instructed to ask before it sends a message, and only some spellings of `rm -rf` are blocked.
- 🙋 **Human Review:** a PR can be merged without a person reading it.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | Every guardrail, with what it stops, where it's set up and how well it works |
| 🔧 [Guardrails that need work](ai_guardrails/_needs_work.md) | The ones rated as needing a change, with a suggestion for each |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, in detail |
