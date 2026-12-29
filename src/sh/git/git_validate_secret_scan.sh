#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Fail a PR whose commits hold a secret, scanning them with the gitleaks settings on main
# Usage: src/sh/git/git_validate_secret_scan.sh "<head sha>" (run from the repo root, on a full checkout of main, with the
#        PR's commits fetched but not checked out, so the PR can't change the settings; needs Go)

# Load reusable shell script vars & functions
# shellcheck source=SCRIPTDIR/../shell_utils.sh
source "$(dirname "${BASH_SOURCE[0]}")/../shell_utils.sh"

# Catch Ctrl+C, so an interrupted run says so and exits 1
trap handle_interruption SIGINT

#=======================================================================
# Variables
#=======================================================================

HEAD_SHA="${1:?Required: latest commit of the PR (arg 1)}"
INSTALL_DIR="$(mktemp -d)"

#=======================================================================
# Functions
#=======================================================================

# Install the gitleaks version the commit hook uses; Go checks the download against its public checksum log
install_gitleaks() {
    local version
    version="$(grep -A1 'repo: https://github.com/gitleaks/gitleaks' .pre-commit-config.yaml | grep -oE 'v[0-9.]+$')"
    GOBIN="${INSTALL_DIR}" go install "github.com/zricethezav/gitleaks/v8@${version}"
}

# Exit 1 if a commit in the PR but not in main holds a secret
scan_pr_commits() {
    # gitleaks passes when the commit is missing, so check for it first
    if ! git cat-file -e "${HEAD_SHA}^{commit}"; then
        print_section_header "${ERROR}" "ERROR: commit ${HEAD_SHA} isn't here, so fetch it before the scan."
        exit 1
    fi
    # skip gitleaks:allow comments, which a PR could add, and include changes made inside merge commits
    if ! "${INSTALL_DIR}/gitleaks" git --redact --verbose --ignore-gitleaks-allow \
        --log-opts="HEAD..${HEAD_SHA} --diff-merges=first-parent"; then
        print_section_header "${ERROR}" "ERROR: the secret scan failed."
        echo "If it found a real secret, replace that secret now, since it's already on GitHub."
        echo "If it's a false alarm, add it to .gitleaksignore in a separate PR. Once that merges, push to this PR or edit"
        echo "its description, since re-running this job would still use the old copy of main."
        exit 1
    fi
    print_section_header "${INFO}" "SUCCESS: the PR's commits hold no secret gitleaks recognises."
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

install_gitleaks
scan_pr_commits

print_section_header "${DEBUG}" "Script execution completed." && echo
