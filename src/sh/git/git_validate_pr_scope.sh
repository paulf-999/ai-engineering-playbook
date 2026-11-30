#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Fail a PR that changes a file outside its declared Scope, or declares none, unless exempt or Dependabot's
# Usage: src/sh/git/git_validate_pr_scope.sh "<pr body>" "<changed files, one per line>" "<comma-separated labels>"
#        "<pr author>" (run from the repo root with the PR event's body and API's files, so no PR checkout is needed)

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
# the PR's changed files, one per line
CHANGED_FILES="${2-}"
# the PR's labels, comma-separated, which may be empty
PR_LABELS="${3-}"
PR_AUTHOR="${4:?Required: login of the PR author (arg 4)}"
# the PR template's heading for the declared paths
SCOPE_HEADING="## :dart: Scope"
SCOPE_EXEMPT_LABEL="scope-exempt"

#=======================================================================
# Functions
#=======================================================================

# Print each path declared as a backticked bullet, such as "- `src/sh/git/`", from the Scope heading to the next one
read_declared_paths() {
    sed -n "/^${SCOPE_HEADING}\$/,/^## /s/^[[:space:]]*- \`\([^\`]*\)\`.*/\1/p" <<< "${PR_BODY}"
}

# Succeed when the file path in $1 sits inside a declared path in $2: "/" covers root-level files, "dir/" covers
# everything under it, and any other path must match the file exactly
is_in_scope() {
    local FILE_PATH="${1}" DECLARED
    while IFS= read -r DECLARED; do
        [[ "${DECLARED}" == "/" && "${FILE_PATH}" != */* ]] && return 0
        [[ "${DECLARED}" == ?*/ && "${FILE_PATH}" == "${DECLARED}"* ]] && return 0
        [[ "${FILE_PATH}" == "${DECLARED}" ]] && return 0
    done <<< "${2}"
    return 1
}

# Exit 1 when nothing is declared, or when a changed file sits outside every declared path
check_scope() {
    local DECLARED_PATHS FILE_PATH OUT_OF_SCOPE=()
    DECLARED_PATHS="$(read_declared_paths)"
    if [[ -z "${DECLARED_PATHS}" ]]; then
        print_section_header "${ERROR}" "ERROR: the PR declares no paths in its Scope section."
        echo "Under '${SCOPE_HEADING}', list each folder (ending /) or file it changes as a backticked bullet, or \`/\` for root-level files."
        exit 1
    fi
    while IFS= read -r FILE_PATH; do
        [[ -z "${FILE_PATH}" ]] && continue
        is_in_scope "${FILE_PATH}" "${DECLARED_PATHS}" || OUT_OF_SCOPE+=("${FILE_PATH}")
    done <<< "${CHANGED_FILES}"
    if [[ ${#OUT_OF_SCOPE[@]} -gt 0 ]]; then
        print_section_header "${ERROR}" "ERROR: ${#OUT_OF_SCOPE[@]} changed file(s) sit outside the declared Scope:"
        printf '  - %s\n' "${OUT_OF_SCOPE[@]}"
        echo "Add their paths to the Scope section, or move the change to its own PR."
        exit 1
    fi
    print_section_header "${INFO}" "SUCCESS: every changed file sits inside the declared Scope."
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

# Dependabot can't fill in a Scope, so its PRs skip the check
if [[ "${PR_AUTHOR}" == "dependabot[bot]" ]]; then
    print_section_header "${INFO}" "Dependabot PR - skip scope check." && echo
    exit 0
fi

# a maintainer labels a PR scope-exempt to let a repo-wide change through (see .github/CONTRIBUTING.md)
if [[ ",${PR_LABELS}," == *",${SCOPE_EXEMPT_LABEL},"* ]]; then
    print_section_header "${INFO}" "PR labelled ${SCOPE_EXEMPT_LABEL} - skip scope check." && echo
    exit 0
fi

check_scope

print_section_header "${DEBUG}" "Script execution completed." && echo
