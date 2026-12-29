#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Check a PR comment for secrets, then post it, so a comment can't be posted unchecked
# Usage: git_review_pr_post.sh check <comment file>
#        git_review_pr_post.sh post <owner/repo> <pr number> <comment file> [id of an earlier comment to update]
#        Exits 0 when the comment is clean, or posted, 1 when it holds a likely secret, and 2 on any other failure

# This script doesn't source shell_utils.sh, which isn't installed with the skill

#=======================================================================
# Variables
#=======================================================================

# known key shapes, then key=value, JSON and single-quoted secrets of 8 or more characters, matched in any letter case
SECRET_SHAPES='AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{22,}|xox[abprs]-[A-Za-z0-9-]+|(^|[^[:alnum:]_-])sk-(ant-|proj-)?[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{35}|(^|[^[:alnum:]_])[rs]k_live_[0-9A-Za-z]{16,}|(password|secret|token|api[_-]?key)[^[:alnum:][:space:]]?[[:space:]]*[:=][[:space:]]*[^[:space:]]{8,}'

#=======================================================================
# Functions
#=======================================================================

# Say what went wrong and exit 2
fail() {
    echo "$1" >&2
    exit 2
}

# Exit 1 naming the line numbers in the text $1 that hold a likely secret, never the text itself
stop_on_secret() {
    local matches status=0
    # a pipe, since bash exits 1 when it can't create the temporary file behind <<<, which would read as no match
    matches="$(printf '%s\n' "$1" | grep -inE -e "${SECRET_SHAPES}")" || status=$?
    # grep exits 1 when nothing matches, and higher when it couldn't run
    [[ "${status}" -eq 1 ]] && return 0
    [[ "${status}" -eq 0 ]] || fail "The secret check couldn't run, so nothing was posted."
    echo "Likely secret on line: $(cut -d: -f1 <<< "${matches}" | paste -sd, -)" >&2
    exit 1
}

#=======================================================================
# Main script logic
#=======================================================================

case "${1:-} $#" in
    "check 2") FILE="$2" ;;
    "post 4" | "post 5")
        REPO="$2" NUMBER="$3" FILE="$4" COMMENT_ID="${5:-}"
        [[ "${REPO}" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || fail "The repo must be owner/repo."
        [[ "${NUMBER}" =~ ^[0-9]+$ ]] || fail "The PR number must be digits."
        [[ "${COMMENT_ID}" =~ ^[0-9]*$ ]] || fail "The comment id must be digits."
        ;;
    *) fail "Usage: git_review_pr_post.sh check <file> | post <owner/repo> <pr number> <file> [comment id]" ;;
esac

# read the file once, so the text that's checked is the text that's posted
COMMENT="$(cat "${FILE}")" || fail "The comment file couldn't be read."
[[ -n "${COMMENT}" ]] || fail "The comment file is empty."
stop_on_secret "${COMMENT}"

if [[ "$1" == check ]]; then
    echo "No known secret shape found."
elif [[ -n "${COMMENT_ID}" ]]; then
    gh api -X PATCH "repos/${REPO}/issues/comments/${COMMENT_ID}" -F body=@- --jq .html_url <<< "${COMMENT}" \
        || fail "GitHub didn't update the comment."
else
    gh pr comment "${NUMBER}" --repo "${REPO}" --body-file - <<< "${COMMENT}" || fail "GitHub didn't post the comment."
fi
