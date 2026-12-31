# 🕳️ Known Gaps

**Purpose:** what this repo's [AI guardrails](../ai_guardrails.md) don't stop.

| Gap | What gets through | What still helps |
|---|---|---|
| 🐍 **Scripts and Unusual Commands** | Scripts that read `.env`, print a login or delete files, and rarer commands such as `rm -irf` | The common commands are blocked |
| 🔎 **Unusual Secrets** | Passwords made of everyday words or in an unknown format, including in old commits and saved prompt reports | gitleaks, a secret scanner, checks each commit and PR for known formats |
| 🧬 **Unsafe Database Queries** | Python queries built with `.join()`, and any in shell or SQL files | Ruff, a Python checker, catches other forms |
| 🚦 **Checks That Don't Block** | PRs that fail other checks, or switch off a test or lint rule | The tests, lint, PR file limit and secret scan must pass, and a PR can't loosen the last two |
| 🙋 **No Human Approval** | PRs that nobody has read | Nothing, as GitHub isn't set to require an approval |
| 📨 **Missed Instructions** | Steps Claude is only told to do, such as asking before it sends a message | Read each draft before saying yes |
