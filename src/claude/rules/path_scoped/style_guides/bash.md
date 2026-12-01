---
paths:
  - "**/*.sh"
---
# 🖥️ Bash Style Guide

**Purpose:** shell scripting standards for safety and consistency, alongside what `shellcheck` checks. This team's variable casing and script helpers are in [`bash_team_conventions.md`](bash_team_conventions.md), which loads with this guide.

## 📄 Script Structure

Start each new script from the repo's own script template, if it has one.

## 🛡️ Safety Flags

Start every script with `#!/bin/bash` then `set -euo pipefail`, so it stops on a failed command, an unset variable or a failed pipe.

## 🏷️ Naming Conventions

- **Functions:** `snake_case`
- **Variables:** one case throughout, the team's in its conventions
- **Script Files:** `snake_case.sh`

## 📦 Variables and Conditionals

- **Quote All References:** use `"${VAR}"`, not `$VAR`, including inside conditionals.
- **Function Scope:** declare local variables with `local`.
- **Prefer `[[ ]]`** over `[ ]`, which is safer and more expressive.

## 📌 General

- **Suppressions:** disable a `shellcheck` warning only with a reason, such as `# shellcheck disable=SC2034  # template placeholder`.
- **Absolute Paths:** use them where the working directory may vary.
- **Comments:** place above the code they describe, and keep them accurate.
