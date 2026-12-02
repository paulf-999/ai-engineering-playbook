#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Fail a PR that changes more than the max number of lines, not counting generated files, unless it's
#              labelled oversized-pr
# Usage: src/sh/git/git_validate_num_line_changes.sh "<comma-separated PR labels>" "<changes><TAB><filename>, one per line>" (run
#        from the repo root, with each file's additions plus deletions from GitHub's PR files API, so no checkout of the
#        PR is needed)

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
# the PR's changed files, one "<changes><TAB><filename>" per line
FILE_CHANGES="${2-}"
# maximum number of lines a PR can change; override via the MAX_LINES_ALLOWED env var
MAX_LINES_CHANGED="${MAX_LINES_ALLOWED:-200}"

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

# Set LINE_COUNT to the sum of each file's changes, skipping generated files
count_changed_lines() {
    local CHANGES FILENAME
    LINE_COUNT=0
    while IFS=$'\t' read -r CHANGES FILENAME; do
        # skip blank lines, and generated files, which tools write rather than people
        if [[ -z "${FILENAME}" ]] || is_generated_file "${FILENAME}"; then
            continue
        fi
        LINE_COUNT=$((LINE_COUNT + CHANGES))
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

# a maintainer labels a PR oversized-pr to let one bulk change through (see .github/CONTRIBUTING.md)
if has_oversized_label "${PR_LABELS}"; then
    print_section_header "${INFO}" "PR labelled ${OVERSIZED_PR_LABEL} - skip line count check." && echo
    exit 0
fi

validate_max_lines_changed
count_changed_lines
check_line_count

print_section_header "${DEBUG}" "Script execution completed." && echo
