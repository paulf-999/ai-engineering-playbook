#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Fail a PR that changes more than the max number of lines, not counting generated files, unless it's
#              labelled oversized-pr. Also warn, without failing, when a PR rewrites a file and grows it more than
#              GROWTH_RATIO times, so the reviewer asks why the new version is bigger.
# Usage: src/sh/git/git_validate_num_line_changes.sh "<comma-separated PR labels>"
#        "<additions><TAB><deletions><TAB><filename>, one per line>" (run from the repo root, with each file's counts
#        from GitHub's PR files API, so no checkout of the PR is needed)

# Load reusable shell script vars & functions
# shellcheck source=SCRIPTDIR/../shell_utils.sh
source "$(dirname "${BASH_SOURCE[0]}")/../shell_utils.sh"
# shellcheck source=SCRIPTDIR/_git_pr_size_utils.sh
source "$(dirname "${BASH_SOURCE[0]}")/_git_pr_size_utils.sh"

# Catch Ctrl+C, so an interrupted run says so and exits 1
trap handle_interruption SIGINT

#=======================================================================
# Variables
#=======================================================================

# the PR's labels, comma-separated, which may be empty
PR_LABELS="${1-}"
# the PR's changed files, one "<additions><TAB><deletions><TAB><filename>" per line
FILE_CHANGES="${2-}"
# maximum number of lines a PR can change; override via the MAX_LINES_ALLOWED env var
MAX_LINES_CHANGED="${MAX_LINES_ALLOWED:-200}"
# a file counts as rewritten once a PR removes at least this many of its lines; override via GROWTH_MIN_DELETIONS
MIN_DELETIONS="${GROWTH_MIN_DELETIONS:-20}"
# warn when a rewritten file's added lines exceed this many times its removed lines; override via GROWTH_RATIO
RATIO="${GROWTH_RATIO:-2}"
# comma-separated globs, such as "docs/*,*.snap", for files the growth warning skips; override via GROWTH_SKIP_PATHS
SKIP_PATHS="${GROWTH_SKIP_PATHS:-}"

#=======================================================================
# Functions
#=======================================================================

# Normalise the line limit to a whole number, or exit 1
validate_max_lines_changed() {
    # the limit must be a whole number (checked after the label skip, which never uses it)
    if ! MAX_LINES_CHANGED="$(to_whole_number "${MAX_LINES_CHANGED}")"; then
        print_section_header "${ERROR}" "ERROR: MAX_LINES_ALLOWED must be a whole number of up to 9 digits, got '${MAX_LINES_ALLOWED}'."
        exit 1
    fi
}

# Normalise the growth settings to whole numbers, or exit 1
validate_growth_settings() {
    if ! MIN_DELETIONS="$(to_whole_number "${MIN_DELETIONS}")"; then
        print_section_header "${ERROR}" "ERROR: GROWTH_MIN_DELETIONS must be a whole number of up to 9 digits, got '${GROWTH_MIN_DELETIONS}'."
        exit 1
    fi
    if ! RATIO="$(to_whole_number "${RATIO}")"; then
        print_section_header "${ERROR}" "ERROR: GROWTH_RATIO must be a whole number of up to 9 digits, got '${GROWTH_RATIO}'."
        exit 1
    fi
}

# Check whether the file path in $1 matches one of the comma-separated globs in SKIP_PATHS
is_skipped_path() {
    local PATTERN
    # the trailing comma ends the last pattern, so read sees every one
    while IFS= read -r -d ',' PATTERN; do
        # unquoted on the right, so the pattern matches as a glob
        # shellcheck disable=SC2053
        [[ -n "${PATTERN}" && "${1}" == ${PATTERN} ]] && return 0
    done <<< "${SKIP_PATHS},"
    return 1
}

# Print a GitHub warning for each rewritten file that grew more than RATIO times, which never fails the check
warn_on_growth() {
    local ADDED REMOVED FILENAME
    while IFS=$'\t' read -r ADDED REMOVED FILENAME; do
        # only rewrites count: a file with few lines removed is being added to, not replaced
        if [[ -z "${FILENAME}" || "${REMOVED}" -lt "${MIN_DELETIONS}" ]] || is_generated_file "${FILENAME}" || is_skipped_path "${FILENAME}"; then
            continue
        fi
        if [[ "${ADDED}" -gt $((REMOVED * RATIO)) ]]; then
            echo "::warning file=${FILENAME}::${ADDED} lines added for ${REMOVED} removed, over ${RATIO} times as many. Say in the PR why the new version needs to be bigger."
        fi
    done <<< "${FILE_CHANGES}"
}

# Set LINE_COUNT to the sum of each file's changes, skipping generated files
count_changed_lines() {
    local ADDED REMOVED FILENAME
    LINE_COUNT=0
    while IFS=$'\t' read -r ADDED REMOVED FILENAME; do
        # skip blank lines, and generated files, which tools write rather than people
        if [[ -z "${FILENAME}" ]] || is_generated_file "${FILENAME}"; then
            continue
        fi
        LINE_COUNT=$((LINE_COUNT + ADDED + REMOVED))
    done <<< "${FILE_CHANGES}"
}

# Compare the line count with the limit, exiting 1 when it's over
check_line_count() {
    if [[ "${LINE_COUNT}" -gt "${MAX_LINES_CHANGED}" ]]; then
        print_section_header "${ERROR}" "ERROR: number of lines changed in PR (${LINE_COUNT}) exceeds the max (${MAX_LINES_CHANGED})."
        echo -e "Split the PR by logical area, or for one bulk change ask a maintainer to add the ${OVERSIZED_PR_LABEL} label (see .github/CONTRIBUTING.md)."
        exit 1
    fi
    print_section_header "${INFO}" "SUCCESS: number of changed lines (${LINE_COUNT}) is within the max (${MAX_LINES_CHANGED})."
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

# the growth warning runs even on oversized-pr PRs, since a bulk change can still bloat a file
validate_growth_settings
warn_on_growth

# a maintainer labels a PR oversized-pr to let one bulk change through (see .github/CONTRIBUTING.md)
if has_oversized_label "${PR_LABELS}"; then
    print_section_header "${INFO}" "PR labelled ${OVERSIZED_PR_LABEL} - skip line count check." && echo
    exit 0
fi

validate_max_lines_changed
count_changed_lines
check_line_count

print_section_header "${DEBUG}" "Script execution completed." && echo
