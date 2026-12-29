#!/bin/bash

# Description: Shared helpers for the PR size checks: the oversized-pr label that exempts a PR, and the files
#              that don't count towards a limit: generated ones and shared plans
# Usage: source "$(dirname "${BASH_SOURCE[0]}")/_git_pr_size_utils.sh" (from a script in src/sh/git/)

#=======================================================================
# Variables
#=======================================================================

# the label a maintainer adds to let one PR exceed the size limits
OVERSIZED_PR_LABEL="oversized-pr"

#=======================================================================
# Functions
#=======================================================================

# Check whether the comma-separated labels in $1 include the oversized-pr label
has_oversized_label() {
    [[ ",${1}," == *",${OVERSIZED_PR_LABEL},"* ]]
}

# Check whether the file path in $1 is generated, such as a lock file or minified or vendored code, or is one of the
# three plan files git-create-pr copies into docs/decisions/claude_change_plans/YYYY/MM/<change>/
# (docs/decisions/adr/log/0012_selective_change_plans.md)
is_generated_file() {
    local FILE_PATH="${1}"
    case "${FILE_PATH##*/}" in
        *.lock | package-lock.json | *.min.js | *.min.css) return 0 ;;
    esac
    [[ "${FILE_PATH}" =~ ^docs/decisions/claude_change_plans/[0-9]{4}/[0-9]{2}/[^/]+/(1_intent|2_spec|3_plan)\.md$ ]] && return 0
    [[ "${FILE_PATH}" == vendor/* || "${FILE_PATH}" == */vendor/* || "${FILE_PATH}" == dist/* || "${FILE_PATH}" == */dist/* ]]
}
