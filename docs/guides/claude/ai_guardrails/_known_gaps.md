# 🕳️ Known Gaps

**Purpose:** what this repo's guardrails don't stop, in detail. It's part of [AI Guardrails](../ai_guardrails.md).

What no guardrail here stops, each confirmed in the settings or by a test:

- 🐍 **Scripts Reading `.env`:** a Python script or `source .env` still reads the file, although `cat .env` is blocked.
- 🚦 **Most CI Checks Don't Block:** `protect_main` requires only the tests, lint and the PR file limit, so a PR can merge while others fail.
- 🔓 **PRs Loosening Their Own Checks:** CI runs the tests and lint, including the secret scan, from the PR's own copy of their settings, so a PR can switch one off and still pass.
- 🙋 **No Human Approval:** `protect_main` requires no approving review, so a PR can merge without a person reading it.
- 📨 **Sending and Deleting:** approval before sending rests on instructions, and the deny rules miss rarer spellings of `rm -rf`, such as `rm -Rvf`, and any script that deletes.
- 🔎 **Secrets of an Unknown Shape:** gitleaks, which scans each commit and PR, misses passwords made of everyday words, unless they're in a connection URL, and random values whose name doesn't suggest a secret. In a connection URL, it misses a password containing brackets, braces, quotes or an unencoded `/`.
- 🧬 **Unsafe Database Queries:** Ruff misses a Python query built from input with `.join()`, and nothing checks shell or SQL files for one, where only the code security rule's advice applies.

The weak guardrails behind some of these, with suggested fixes, are in [Guardrails That Need Work](_needs_work.md).
