#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Give a verdict on whether a PR is over-engineered, failing it when it rewrites a file and grows it more
#              than GROWTH_RATIO times, unless its description says why the new version needs to be bigger
# Usage: src/sh/git/git_validate_pr_growth.sh "<additions><TAB><deletions><TAB><filename>, one per line>" "<pr body>"
#        (run from the repo root, with each file's counts from GitHub's PR files API and the body from the PR event, so no
#        checkout of the PR is needed)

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

# the PR's changed files, one "<additions><TAB><deletions><TAB><filename>" per line
FILE_CHANGES="${1-}"
# the PR body, which may be empty
PR_BODY="${2-}"
# a file counts as rewritten once a PR removes at least this many of its lines; override via GROWTH_MIN_DELETIONS
MIN_DELETIONS="${GROWTH_MIN_DELETIONS:-20}"
# a rewritten file is over-engineered when its added lines exceed this many times its removed lines; override via
# GROWTH_RATIO
RATIO="${GROWTH_RATIO:-2}"
# comma-separated globs, such as "docs/*,*.snap", for files the check skips; override via GROWTH_SKIP_PATHS
SKIP_PATHS="${GROWTH_SKIP_PATHS:-}"
# the GitHub Actions job summary file, or /dev/null when run outside Actions
SUMMARY_FILE="${GITHUB_STEP_SUMMARY:-/dev/null}"

#=======================================================================
# Functions
#=======================================================================

# Normalise the settings to whole numbers, or exit 1
validate_settings() {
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
        # shellcheck disable=SC2053  # unquoted on the right, so the pattern matches as a glob
        [[ -n "${PATTERN}" && "${1}" == ${PATTERN} ]] && return 0
    done <<< "${SKIP_PATHS},"
    return 1
}

# Set FLAGGED to one "- <filename>: <reason>" line per rewritten file that grew too much
find_grown_files() {
    local ADDED REMOVED FILENAME TIMES REASON
    FLAGGED=""
    while IFS=$'\t' read -r ADDED REMOVED FILENAME; do
        # only rewrites count: a file with few lines removed is being added to, not replaced
        if [[ -z "${FILENAME}" || "${REMOVED}" -eq 0 || "${REMOVED}" -lt "${MIN_DELETIONS}" ]] || is_generated_file "${FILENAME}" || is_skipped_path "${FILENAME}"; then
            continue
        fi
        if [[ "${ADDED}" -gt $((REMOVED * RATIO)) ]]; then
            # the growth as a ratio to 2 decimal places, using whole-number maths
            TIMES="$((ADDED * 100 / REMOVED))"
            TIMES="$((TIMES / 100)).$(printf '%02d' $((TIMES % 100)))"
            REASON="${REMOVED} lines removed, so it counts as a rewrite (${MIN_DELETIONS} or more)."
            REASON+=" It then added ${ADDED} lines, ${TIMES} times the lines removed, over the ${RATIO}x limit."
            # an annotation on the file in the PR's checks and diff
            echo "::warning file=${FILENAME}::${REASON}"
            FLAGGED+="- ${FILENAME}: ${REASON}"$'\n'
        fi
    done <<< "${FILE_CHANGES}"
}

# Print the reason the PR body gives on a line starting "Over-engineering reason:", in bold or a bullet or neither, or
# nothing when there's no such line or no reason after it
growth_reason() {
    # grep exits 1 when nothing matches, so don't let set -e stop the script
    grep -iE '^[[:space:]]*([-*][[:space:]]+)?(\*\*)?over-engineering reason:(\*\*)?[[:space:]]*[^[:space:]]' <<< "${PR_BODY}" \
        | head -1 | sed -E 's/^[^:]*:(\*\*)?[[:space:]]*//' | tr -d '\r' || true
}

# Print the verdict and add it to the job summary, setting VERDICT_CODE to 1 for yes and 0 for no
report_verdict() {
    local REASON
    VERDICT_CODE=0
    if [[ -z "${FLAGGED}" ]]; then
        echo "## Over-engineered = no" | tee -a "${SUMMARY_FILE}"
        return
    fi
    REASON="$(growth_reason)"
    [[ -n "${REASON}" ]] || VERDICT_CODE=1
    {
        echo "## Over-engineered = $([[ -n "${REASON}" ]] && echo "no, with a reason" || echo yes)"
        echo "These rewritten files grew more than ${RATIO} times their removed lines:"
        echo -n "${FLAGGED}"
        if [[ -n "${REASON}" ]]; then
            printf 'The PR says why: %s\n' "${REASON}"
        else
            echo "Shrink them, or add a line to the PR description starting 'Over-engineering reason:' that says why the new"
            echo "version needs to be bigger."
        fi
    } | tee -a "${SUMMARY_FILE}"
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

validate_settings
find_grown_files
report_verdict

print_section_header "${DEBUG}" "Script execution completed." && echo
exit "${VERDICT_CODE}"
