#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Score whether a PR is over-engineered on two indicators, its size and how much it grows the files it
#              rewrites, explaining each reason and failing when either trips
# Usage: src/sh/git/git_validate_pr_growth.sh "<comma-separated PR labels>"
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
# the most lines a PR can change before the size indicator trips, shared with the line-limit check
MAX_LINES="${MAX_LINES_ALLOWED:-200}"
# a file counts as rewritten once a PR removes at least this many of its lines; override via GROWTH_MIN_DELETIONS
MIN_DELETIONS="${GROWTH_MIN_DELETIONS:-20}"
# a rewritten file is over-engineered when its added lines exceed this many times its removed lines; override via
# GROWTH_RATIO
RATIO="${GROWTH_RATIO:-2}"
# comma-separated globs, such as "docs/*,*.snap", for files the growth indicator skips; override via GROWTH_SKIP_PATHS
SKIP_PATHS="${GROWTH_SKIP_PATHS:-}"
# the GitHub Actions job summary file, or /dev/null when run outside Actions
SUMMARY_FILE="${GITHUB_STEP_SUMMARY:-/dev/null}"

#=======================================================================
# Functions
#=======================================================================

# Normalise the settings to whole numbers, or exit 1
validate_settings() {
    local NAME VALUE
    for NAME in MAX_LINES_ALLOWED GROWTH_MIN_DELETIONS GROWTH_RATIO; do
        VALUE="${!NAME-}"
        if [[ -n "${VALUE}" ]] && ! to_whole_number "${VALUE}" > /dev/null; then
            print_section_header "${ERROR}" "ERROR: ${NAME} must be a whole number of up to 9 digits, got '${VALUE}'."
            exit 1
        fi
    done
    MAX_LINES="$(to_whole_number "${MAX_LINES}")"
    MIN_DELETIONS="$(to_whole_number "${MIN_DELETIONS}")"
    RATIO="$(to_whole_number "${RATIO}")"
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

# Set LINE_COUNT to the lines changed outside generated files, and FLAGGED to a reason line per over-grown rewrite
score_changes() {
    local ADDED REMOVED FILENAME TIMES REASON
    LINE_COUNT=0
    FLAGGED=""
    while IFS=$'\t' read -r ADDED REMOVED FILENAME; do
        # skip blank lines, and generated files, which tools write rather than people
        if [[ -z "${FILENAME}" ]] || is_generated_file "${FILENAME}"; then
            continue
        fi
        LINE_COUNT=$((LINE_COUNT + ADDED + REMOVED))
        # only rewrites count: a file with few lines removed is being added to, not replaced
        if [[ "${REMOVED}" -eq 0 || "${REMOVED}" -lt "${MIN_DELETIONS}" || "${ADDED}" -le $((REMOVED * RATIO)) ]] || is_skipped_path "${FILENAME}"; then
            continue
        fi
        # the growth as a ratio to 2 decimal places, using whole-number maths
        TIMES="$((ADDED * 100 / REMOVED))"
        TIMES="$((TIMES / 100)).$(printf '%02d' $((TIMES % 100)))"
        REASON="${REMOVED} lines removed, so it counts as a rewrite (${MIN_DELETIONS} or more)."
        REASON+=" It then added ${ADDED} lines, ${TIMES} times the lines removed, over the ${RATIO}x limit."
        # an annotation on the file in the PR's checks and diff
        echo "::error file=${FILENAME}::${REASON}"
        FLAGGED+="- ${FILENAME}: ${REASON}"$'\n'
    done <<< "${FILE_CHANGES}"
}

# Set SIZE_ROW and GROWTH_ROW to each indicator's result and reason, and TRIPPED to how many tripped
score_indicators() {
    local COUNT
    TRIPPED=0
    if has_oversized_label "${PR_LABELS}"; then
        SIZE_ROW="⏭️ skipped | labelled ${OVERSIZED_PR_LABEL}, a bulk change a maintainer approved"
    elif [[ "${LINE_COUNT}" -gt "${MAX_LINES}" ]]; then
        SIZE_ROW="❌ tripped | ${LINE_COUNT} lines changed, over the ${MAX_LINES}-line limit"
        TRIPPED=1
    else
        SIZE_ROW="✅ ok | ${LINE_COUNT} lines changed, within the ${MAX_LINES}-line limit"
    fi
    COUNT="$(grep -c . <<< "${FLAGGED}" || true)"
    GROWTH_ROW="✅ ok | no rewritten file grew more than ${RATIO} times"
    if [[ "${COUNT}" -gt 0 ]]; then
        GROWTH_ROW="❌ tripped | ${COUNT} rewritten file(s) grew more than ${RATIO} times, listed below"
        TRIPPED=$((TRIPPED + 1))
    fi
}

# Print the verdict, score and reasons, and add them to the job summary
report_verdict() {
    local VERDICT="no"
    [[ "${TRIPPED}" -gt 0 ]] && VERDICT="yes"
    {
        echo "## Over-engineered: ${VERDICT} (${TRIPPED} of 2 indicators tripped)"
        echo
        echo "| Indicator | Result | Why |"
        echo "|---|---|---|"
        echo "| 📏 PR size | ${SIZE_ROW} |"
        echo "| 🎈 Rewritten-file growth | ${GROWTH_ROW} |"
        if [[ "${VERDICT}" == "yes" ]]; then
            echo -e "\n${FLAGGED}"
            echo "Split or shrink the change, or say in the PR why it needs to be this big."
        fi
    } | tee -a "${SUMMARY_FILE}"
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

validate_settings
score_changes
score_indicators
report_verdict

print_section_header "${DEBUG}" "Script execution completed." && echo
# exit 1 when any indicator tripped, so the job fails
exit $((TRIPPED > 0 ? 1 : 0))
