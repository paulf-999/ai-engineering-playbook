# 🛡️ AI Guardrails

**Purpose:** what stops an AI assistant from doing harm in this repo, how firmly, and what still gets through.

## 🧭 What They Are

This repo is worked on with Claude Code, an AI assistant that can edit files, run commands and publish changes. That makes it quick, but it can also make mistakes, such as deleting files or sharing a password.

A guardrail is anything that stops, discourages or flags such a mistake. No single one catches everything, so the repo uses several, and a mistake missed by one can be caught by another.

## 🪜 Where They Act

Guardrails apply at three points, from Claude's first edit to the change joining `main`, the repo's shared version:

| When | What guards it | Example |
|---|---|---|
| 💻 **While Claude works** | Settings that block commands, written rules Claude reads, and hooks, which are scripts that run automatically | Claude is blocked from opening a `.env` file directly, where passwords are often kept |
| 🧰 **When Claude does a set task** | Limits built into skills, which are saved instructions for a task, and agents, which are helpers Claude hands work to | The agent that reviews code can't edit it |
| 🔀 **Before a change is accepted** | Automatic checks when a change is saved to the repo's history, and again on GitHub when it's proposed as a pull request (PR) | A PR can't join `main` while its tests fail |

## 🚦 How Firm They Are

Some guardrails block an action, while others only ask Claude not to do it:

| Strength | What it does | Example |
|---|---|---|
| 🧱 **Enforced** | Blocks the action | GitHub refuses changes sent straight to `main` without a PR |
| 🔔 **Reminder** | Blocks at first, then lets it through | Claude is sent back once if it tries to finish without running the repo's tests and other checks |
| 📣 **Reported** | Flags the problem without blocking | A PR of over 200 lines gets a failed check, but can still be merged |
| 📖 **Advisory** | Tells Claude what to do, with nothing to stop it | A rule asks Claude to show you a message, such as an email or a PR comment, before sending it |

## 🕳️ What They Don't Stop

These are the main gaps, so don't rely on the guardrails alone:

- 🔑 **Passwords in Files:** Claude can't open a `.env` file directly, but a script it runs still can.
- 📨 **Sending and Deleting:** only instructions stop Claude sending a message without asking, and some ways of deleting files aren't blocked.
- 🙋 **Human Review:** a PR can be merged without a person reading it.

## 📚 Find Out More

| Page | What it covers |
|---|---|
| 📋 [All guardrails](ai_guardrails/_all_guardrails.md) | Every guardrail, with what it stops, where it's set up and how well it works |
| 🔧 [Guardrails that need work](ai_guardrails/_needs_work.md) | The weak ones, with a suggested fix for each |
| 🕳️ [Known gaps](ai_guardrails/_known_gaps.md) | Everything the guardrails are known to miss, in detail |
