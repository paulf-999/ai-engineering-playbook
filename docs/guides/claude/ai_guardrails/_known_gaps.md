# 🕳️ Known Gaps

**Purpose:** what this repo's guardrails don't stop, and the changes to them the maintainer has turned down. It's part of [AI Guardrails](../ai_guardrails.md).

## 🕳️ What Gets Through

What no guardrail here stops, each confirmed in the settings or by a test:

| Gap | What gets through | What's still covered |
|---|---|---|
| 🐍 **Scripts Reading `.env`** | A script file or heredoc that opens `.env`, a command naming another version, such as `source .env.local`, or a read of a less common version, such as `.env.qa`, outside the current folder. A Python, Node or `bash -c` command can also name a file that has only a `Read` rule, such as `.pypirc` or an SSH key with an unusual name | `cat .env`, `source .env`, and Python, Node or `bash -c` commands naming `.env` are blocked |
| 🎟️ **Commands That Print a Login** | Less common ones, such as `gcloud config config-helper` or `gh auth status -at`, and any script file that runs one | `gh auth token`, `gh auth status --show-token` and `gcloud auth print-access-token` are blocked, even inside `bash -c`. The Read tool, `cat`, and Python, Node or `bash -c` commands are refused the GitHub CLI, Docker, Google Cloud and dbt login files, though a dbt `profiles.yml` outside a `.dbt/` folder can still be read |
| 🚦 **Most CI Checks Don't Block** | A PR can merge while other checks fail | `protect_main` requires the tests, lint, the PR file limit and the secret scan |
| 🔓 **PRs Loosening Their Own Checks** | A PR can switch off a test or lint check and still pass, since CI uses the PR's own settings | The PR file limit and the secret scan, which run from `main`'s copy |
| 🙋 **No Human Approval** | A PR can merge without a person reading it | Nothing, as `protect_main` requires no approving review |
| 📨 **Sending without Approval** | Claude can send a message without asking first | Only instructions tell it to ask |
| 🗑️ **Unusual Deletes** | `rm -irf`, `grm -rf`, `rm -rf` inside `find -exec` or `bash -c`, and any script that deletes. In a live test, none was blocked outright, but each command tried needed approval, as the default permission mode asks first | The deny rules block the common spellings, even behind `/bin/rm` or `sudo`, as tested on Claude Code 2.1.358. Other versions may differ |
| 🔎 **Secrets of an Unknown Shape** | Passwords made of everyday words, and random values whose name doesn't suggest a secret | gitleaks scans each commit and PR for other secrets |
| 🙈 **Secrets in a Prompt Report** | A secret in plain prose, such as "the password is" followed by one, a value of under 8 characters, a value with no digit after a bold label such as **Password:**, a `Pwd=` value starting with `/` after a semicolon and a space, or a key format the script has no pattern for | The capture script masks common key formats, password-like values, bearer tokens, and passwords in connection URLs and `curl -u` logins |
| 🕰️ **Secrets in Old Commits** | A secret already on `main` that only a newer gitleaks version or rule would recognise | CI scanned all of `main`'s history on 2026-12-29, and each new PR's commits are scanned |
| 🔗 **Passwords in Connection URLs** | A password containing brackets, braces, quotes or an unencoded `/` | gitleaks catches others, even everyday words |
| 🧬 **Unsafe Database Queries** | A Python query built from input with `.join()`, and any in shell or SQL files | Ruff checks Python for other forms, and the code security rule advises on all three |

## 🤝 Changes Turned Down

The maintainer decided on 2026-12-29 or 30 to leave these guardrails as they are, so don't suggest the change again without new evidence.

| Guardrail | Change turned down | Reason |
|---|---|---|
| ⛔ Block risky deletes and password reads | Turn on Claude Code's sandbox, so scripts can't read `.env` | Not for now, since it can break `gh` and git over SSH on macOS |
| ✅ Remind Claude to run the tests before it finishes | Count edits by subagents (helper Claudes) | Subagents used edit tools on this repo in only 2 of 476 past sessions, and the hook would have missed files in 1. Their shell edits weren't counted |
| 🚦 Make Claude ask before big changes | Ask before any tool that sends or publishes | The extra prompts would be disruptive |
| 🚦 Make Claude ask before big changes | Block the 5th file edited with no go-ahead | It would have blocked none of the 39 past sessions that edited that many repo files with Claude's edit tools |
| 📬 Approve pages and tickets before they're created | Ask before the tools that create pages and tickets | The extra prompts would be disruptive |
| 🏷️ Commit message | Restore the PR title check | It was removed in [#604](https://github.com/paulf-999/ai-engineering-playbook/pull/604) on 2026-11-27 as too obtrusive, and all 180 commits on `main` from then to [#794](https://github.com/paulf-999/ai-engineering-playbook/pull/794) still fit the format |
| 🎈 Warn when a rewrite makes code much longer | Cover new files too | It's a prompt for reviewers, and the [200-line PR limit](../../../../src/sh/git/git_validate_num_line_changes.sh) already counts new files |
| 👤 Name an owner for each high-risk file | Remove the file until there's a second maintainer | The repo is meant for use at work too, so the file is now [protected](../../../../maintenance/protected_files.md) |
