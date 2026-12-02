#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Verify the git branch name follows the naming standard, by running it through a pluggable rule engine
# Usage: src/sh/git/git_validate_branch_name.sh [branch name to validate]
#        (falls back to the currently checked-out branch; run from the repo root)

# Load reusable shell script vars & functions
# shellcheck source=SCRIPTDIR/../shell_utils.sh
source "$(dirname "${BASH_SOURCE[0]}")/../shell_utils.sh"

# Catch Ctrl+C, so an interrupted run says so and exits 1
trap handle_interruption SIGINT

#=======================================================================
# Variables
#=======================================================================

# the branch name under validation: the argument if given, else the checked-out branch
LOCAL_GIT_BRANCH_NAME="${1:-$(git rev-parse --abbrev-ref HEAD)}"
# the allowed branch prefixes, kept in an array so new ones can be registered later
ALLOWED_PREFIXES=("feature" "hotfix")
# the character class each part of the description may use
DESCRIPTION_CHARSET="a-z0-9_"
# the separator between the prefix and the description
PREFIX_SEPARATOR="/"
# the ordered list of rule functions the engine runs against the branch name
VALIDATION_RULES=("rule_has_separator" "rule_prefix_is_allowed" "rule_description_is_present" "rule_description_charset")
# the branches the hook skips when called with no argument
SKIPPABLE_BRANCHES=("main" "HEAD")
# the failed rules, collected by the engine for the error report
FAILED_RULES=()
# the regex for valid git branch names, built from the parts above
VALID_GIT_BRANCH_NAME=""

#=======================================================================
# Functions
#=======================================================================

# Join the arguments after the first with the separator in $1
join_by() {
    local SEPARATOR="${1}"
    shift
    local FIRST="${1-}"
    shift || true
    printf '%s' "${FIRST}" "${@/#/${SEPARATOR}}"
}

# Build VALID_GIT_BRANCH_NAME from the registered prefixes, separator and charset
build_branch_name_regex() {
    local PREFIX_GROUP
    PREFIX_GROUP="$(join_by "|" "${ALLOWED_PREFIXES[@]}")"
    VALID_GIT_BRANCH_NAME="^(${PREFIX_GROUP})${PREFIX_SEPARATOR}[${DESCRIPTION_CHARSET}]+$"
}

# Return the part of the branch name before the separator
get_prefix() {
    echo "${LOCAL_GIT_BRANCH_NAME%%"${PREFIX_SEPARATOR}"*}"
}

# Return the part of the branch name after the separator
get_description() {
    echo "${LOCAL_GIT_BRANCH_NAME#*"${PREFIX_SEPARATOR}"}"
}

# Rule: the branch name contains the separator
rule_has_separator() {
    [[ "${LOCAL_GIT_BRANCH_NAME}" == *"${PREFIX_SEPARATOR}"* ]]
}

# Rule: the prefix is one of the registered prefixes
rule_prefix_is_allowed() {
    local PREFIX ALLOWED
    PREFIX="$(get_prefix)"
    for ALLOWED in "${ALLOWED_PREFIXES[@]}"; do
        [[ "${PREFIX}" == "${ALLOWED}" ]] && return 0
    done
    return 1
}

# Rule: the description isn't empty
rule_description_is_present() {
    [[ -n "$(get_description)" ]]
}

# Rule: the description uses only the allowed characters
rule_description_charset() {
    [[ "$(get_description)" =~ ^[${DESCRIPTION_CHARSET}]+$ ]]
}

# Run every registered rule, collecting the names of those that fail in FAILED_RULES
run_validation_engine() {
    local RULE
    FAILED_RULES=()
    for RULE in "${VALIDATION_RULES[@]}"; do
        if ! "${RULE}"; then
            FAILED_RULES+=("${RULE}")
        fi
    done
    [[ ${#FAILED_RULES[@]} -eq 0 ]]
}

# Check whether the current branch is one the hook skips when called with no argument
is_skippable_branch() {
    local BRANCH
    for BRANCH in "${SKIPPABLE_BRANCHES[@]}"; do
        [[ "${LOCAL_GIT_BRANCH_NAME}" == "${BRANCH}" ]] && return 0
    done
    return 1
}

# Explain the naming standard, the rules that failed and how to fix an invalid branch name
print_branch_name_error() {
    print_section_header "${ERROR}" "ERROR: Invalid Git branch name."
    echo -e "Local git branch name = ${LOCAL_GIT_BRANCH_NAME}"
    echo -e "Failed rules: $(join_by ", " "${FAILED_RULES[@]}")"
    echo -e "Git branch name needs to adhere to the following regex: ${VALID_GIT_BRANCH_NAME}."
    echo -e "E.g.: feature/add_login_page or hotfix/fix_null_check"
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

build_branch_name_regex

# Called with no argument on a skippable branch, such as main or a detached HEAD mid-rebase, there's nothing to check:
# no-commit-to-branch already guards main, and CI always passes the branch name in
if [[ $# -eq 0 ]] && is_skippable_branch; then
    print_section_header "${INFO}" "SKIPPED: ${LOCAL_GIT_BRANCH_NAME} is a skippable branch, so there's nothing to validate"
    exit 0
fi

if ! run_validation_engine; then
    print_branch_name_error
    exit 1
fi
print_section_header "${INFO}" "SUCCESS: every validation rule passed for ${LOCAL_GIT_BRANCH_NAME}"

print_section_header "${DEBUG}" "Script execution completed." && echo
