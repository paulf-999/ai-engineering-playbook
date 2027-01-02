# 🕳️ Known Gaps

**Purpose:** what this repo's [AI guardrails](../ai_guardrails.md) don't stop, so you know what to check yourself.

| Gap | What gets through | What still helps |
|---|---|---|
| 🙋 **No Human Approval** | PRs nobody has read | Nothing, as GitHub isn't set to [require an approval](_all_guardrails/_common_practice_guardrails.md#-require-a-persons-approval) |
| 📨 **Missed Instructions** | Steps Claude is only told to do, such as asking before it sends a message | Read each draft before saying yes |
| 🐍 **Scripts and Unusual Commands** | Scripts that read `.env`, print a login or delete files, and rarer commands such as `rm -irf` | Common commands are blocked |
| 🔌 **Files Opened by MCP Servers** | Blocked files, such as `.env`, that a connected server opens itself | [Checking each server](_all_guardrails/_common_practice_guardrails.md#2️⃣-add-when-you-need-them) before connecting it |
| 🔎 **Unusual Secrets** | Passwords made of everyday words or in an unknown format, including in old commits and saved prompt reports | gitleaks checks each commit and PR for known formats |
| 🧬 **Unsafe Database Queries** | Python queries built with `.join()`, and any in shell or SQL files | Ruff catches other forms |
| 🚦 **Checks That Don't Block** | PRs that fail other checks, or switch off a test or lint rule | Tests, lint, PR file limit and secret scan must pass, and a PR can't loosen the file limit or scan |

## 🙋 Why the Approval Gap Matters More for a Team

- 👤 **Working Alone:** the person who merges a PR is also the one who answers for it, so their merge is the approval.
- 👥 **In a Team:** anyone can merge a PR that nobody else has read, and each person may assume someone else checked it.
