# 🛡️ AI Guardrails

**Purpose:** what stops an AI assistant from doing harm in this repo, how firmly, and what still gets through.

## 🧭 What They Are

Claude Code can edit files, run commands and publish changes, so it can also make mistakes, such as deleting files or leaking a password. A guardrail is a check, setting or rule that stops, discourages or flags one. No single guardrail catches everything, so this repo layers several.

## 🔝 The Main Guardrails

The ones that matter most, by what they stop Claude doing. The next section explains how firm each one is:

| What it stops | The main guardrail | How firm |
|---|---|---|
| 🔑 **Leaking secrets** | Claude can't open `.env` or key files directly, and GitHub rejects pushes containing known types of secret | 🧱 Enforced |
| 🗑️ **Deleting folders** | Common forms of `rm -rf` are blocked | 🧱 Enforced |
| 🗺️ **Building the wrong thing** | A long plan needs an Intent and Spec, and a second Claude reviews it before you see it | 🧱 Enforced, then 🔔 Reminder |
| ✅ **Calling broken work done** | Claude is sent back once if the repo's checks haven't passed | 🔔 Reminder |
| 🔀 **Breaking `main`** | Changes need a PR of 20 files or fewer, with tests and lint passing | 🧱 Enforced |
| 📨 **Sending things you haven't seen** | A rule tells Claude to show you first | 📖 Advisory |
| 🌙 **Overreaching while unattended** | The nightly job can edit only rule files, and only opens draft PRs | 🧱 Enforced |

## 🚦 How Firm They Are

Some guardrails block an action, while others only ask Claude not to do it:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub rejects direct pushes to `main` |
| 🔔 **Reminder** | Blocks at first, then lets it through | Claude is sent back once if it changed files and the repo's checks, such as its tests, haven't passed since |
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
