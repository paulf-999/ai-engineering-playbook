#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Fail a PR that changes more than the max number of lines, not counting lock files, unless it's on a
#              release/ branch
# Usage: src/sh/git/git_validate_num_line_changes.sh <git branch name> "<changes><TAB><filename>, one per line>" (run
#        from the repo root, with each file's additions plus deletions from GitHub's PR files API, so no checkout of the
#        PR is needed)

# Load reusable shell script vars & functions
# shellcheck source=SCRIPTDIR/../shell_utils.sh
source "$(dirname "${BASH_SOURCE[0]}")/../shell_utils.sh"

# Catch Ctrl+C, so an interrupted run says so and exits 1
trap handle_interruption SIGINT

#=======================================================================
# Variables
#=======================================================================

GIT_BRANCH_NAME="${1:?Required: git branch name (arg 1)}"
# the PR's changed files, one "<changes><TAB><filename>" per line
FILE_CHANGES="${2-}"
# maximum number of lines a PR can change; override via the MAX_LINES_ALLOWED env var
MAX_LINES_CHANGED="${MAX_LINES_ALLOWED:-200}"

#=======================================================================
# Functions
#=======================================================================

# Check whether the branch is a release/ branch
is_release_branch() {
    [[ "${GIT_BRANCH_NAME}" == release/* ]]
}

# Normalise the line limit to a whole number, or exit 1
validate_max_lines_changed() {
    # the limit must be a whole number (checked after the release skip, which never uses it)
    if ! MAX_LINES_CHANGED="$(to_whole_number "${MAX_LINES_CHANGED}")"; then
        print_section_header "${ERROR}" "ERROR: MAX_LINES_ALLOWED must be a whole number of up to 9 digits, got '${MAX_LINES_ALLOWED}'."
        exit 1
    fi
}

# Set LINE_COUNT to the sum of each file's changes, skipping generated lock files
count_changed_lines() {
    local CHANGES FILENAME
    LINE_COUNT=0
    while IFS=$'\t' read -r CHANGES FILENAME; do
        # skip blank lines, and lock files, which tools generate rather than people write
        if [[ -z "${FILENAME}" || "${FILENAME}" == *.lock || "${FILENAME##*/}" == "package-lock.json" ]]; then
            continue
        fi
        LINE_COUNT=$((LINE_COUNT + CHANGES))
    done <<< "${FILE_CHANGES}"
}

# Compare the line count with the limit, exiting 1 when it's over
check_line_count() {
    if [[ "${LINE_COUNT}" -gt "${MAX_LINES_CHANGED}" ]]; then
        print_section_header "${ERROR}" "ERROR: number of lines changed in PR (${LINE_COUNT}) exceeds the max (${MAX_LINES_CHANGED})."
        echo -e "Split the PR by logical area, or use a release/ branch for one bulk change (see docs/guides/git_branching_strategy.md)."
        exit 1
    fi
    print_section_header "${INFO}" "SUCCESS: number of changed lines (${LINE_COUNT}) is within the max (${MAX_LINES_CHANGED})."
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

# release branches are for large bulk changes (see docs/guides/git_branching_strategy.md), so they skip the check
if is_release_branch; then
    print_section_header "${INFO}" "Release branch - skip line count check." && echo
    exit 0
fi

validate_max_lines_changed
count_changed_lines
check_line_count

print_section_header "${DEBUG}" "Script execution completed." && echo
