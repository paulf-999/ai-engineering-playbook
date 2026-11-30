#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Fail a PR whose body doesn't tick exactly one allowed risk level, unless it's on a release/ branch or
#              Dependabot opened it
# Usage: src/sh/git/git_validate_risk_level.sh "<pr body>" "<git branch name>" "<pr author>" (run from the repo root,
#        with the body from the PR event, so no checkout of the PR is needed)

# Load reusable shell script vars & functions
# shellcheck source=SCRIPTDIR/../shell_utils.sh
source "$(dirname "${BASH_SOURCE[0]}")/../shell_utils.sh"

# Catch Ctrl+C, so an interrupted run says so and exits 1
trap handle_interruption SIGINT

#=======================================================================
# Variables
#=======================================================================

# the PR body, which may be empty
PR_BODY="${1-}"
GIT_BRANCH_NAME="${2:?Required: git branch name (arg 2)}"
PR_AUTHOR="${3:?Required: login of the PR author (arg 3)}"
# the risk levels a PR can tick, matching the PR template's Risk Level section
ALLOWED_RISK_LEVELS=("low-risk" "medium-risk" "high-risk")

#=======================================================================
# Functions
#=======================================================================

# Print how many template lines tick an allowed risk level, such as "- [x] `low-risk`: ..."
count_ticked_levels() {
    local levels_pattern
    levels_pattern="$(IFS='|'; echo "${ALLOWED_RISK_LEVELS[*]}")"
    # grep exits 1 when nothing matches, so don't let set -e stop the script
    grep -ciE "^[[:space:]]*- \[x\] \`(${levels_pattern})\`" <<< "${PR_BODY}" || true
}

# Exit 1 unless exactly one allowed risk level is ticked
check_risk_level() {
    local ticked
    ticked="$(count_ticked_levels)"
    if [[ "${ticked}" -ne 1 ]]; then
        print_section_header "${ERROR}" "ERROR: the PR ticks ${ticked} risk levels, but must tick exactly one."
        echo "Tick one of these in the PR description's Risk Level section: ${ALLOWED_RISK_LEVELS[*]}."
        exit 1
    fi
    print_section_header "${INFO}" "SUCCESS: the PR ticks one risk level."
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

# release branches are for bulk changes and Dependabot can't tick a box, so both skip the check
if [[ "${GIT_BRANCH_NAME}" == release/* || "${PR_AUTHOR}" == "dependabot[bot]" ]]; then
    print_section_header "${INFO}" "Release branch or Dependabot PR - skip risk level check." && echo
    exit 0
fi

check_risk_level

print_section_header "${DEBUG}" "Script execution completed." && echo
