#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Run claude-kaizen unattended: draft one rule from the playbook's feedback notes in a scratch worktree,
#              A/B test it, and open a draft PR only when it helps, logging every exit to _skill_data/claude_kaizen/nightly.log
# Usage: src/sh/claude_run_kaizen_nightly.sh (KAIZEN_REPO and KAIZEN_MEMORY_DIR override the repo and notes folder)

# Load reusable shell script vars & functions
# shellcheck source=SCRIPTDIR/shell_utils.sh
source "$(dirname "${BASH_SOURCE[0]}")/shell_utils.sh"

# Catch Ctrl+C, so an interrupted run says so and exits 1
trap handle_interruption SIGINT

#=======================================================================
# Variables
#=======================================================================

# the main checkout, not a worktree, since auto-memory files its notes under the main checkout's path
REPO="${KAIZEN_REPO:-$(dirname "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --path-format=absolute --git-common-dir)")}"
CONFIG_DIR="${CLAUDE_CONFIG_DIR:-${HOME}/.claude}"
# auto-memory names a project's folder after its path, with every other character turned into a dash
MEMORY_DIR="${KAIZEN_MEMORY_DIR:-${CONFIG_DIR}/projects/${REPO//[^A-Za-z0-9]/-}/memory}"
KAIZEN_DIR="${CONFIG_DIR}/_skill_data/claude_kaizen"
TODAY="$(date +%Y-%m-%d)"
BRANCH="feature/kaizen_rule_${TODAY//-/_}"
# new feedback notes needed before a run
THRESHOLD=5
# caps on the unattended draft, since make evals already caps each of its runs at 15 turns and 15 minutes
DRAFT_TURNS=30
DRAFT_TOOLS="Read,Glob,Grep,Edit"
DRAFT_SECONDS="${KAIZEN_DRAFT_SECONDS:-1800}"
SCRATCH=""

#=======================================================================
# Functions
#=======================================================================

# Append one line for this exit to nightly.log, then exit 0, since every outcome is an expected one
finish() {
    echo "$(date -u +%Y-%m-%dT%H:%MZ) result=${1}${2:+ ${2}}" >> "${KAIZEN_DIR}/nightly.log"
    print_section_header "${DEBUG}" "Script execution completed." && echo
    exit 0
}

# Append a completed run to runs.log, which also resets the count of new notes
log_run() {
    echo "${TODAY} notes=${NEW_NOTES} proposed=${1} kept=${2}" >> "${KAIZEN_DIR}/runs.log"
}

# Remove the scratch worktree and the local branch, which the pushed branch no longer needs
# shellcheck disable=SC2317,SC2329  # reached through the EXIT trap, which shellcheck can't follow
clean_up() {
    [[ -n "${SCRATCH}" ]] || return 0
    git -C "${REPO}" worktree remove --force "${SCRATCH}/repo" 2> /dev/null || true
    git -C "${REPO}" branch -q -D "${BRANCH}" 2> /dev/null || true
    rm -rf "${SCRATCH}"
}

# Succeed when the draft's staged changes or summary hold an email address or a known secret shape, the review skill's
# patterns
looks_leaky() {
    local TEXT
    # stage first, so a new file the draft created is checked too, since a plain git diff skips untracked files
    git -C "${SCRATCH}/repo" add -A src/claude/rules
    # read the text first, since grep -q exits early, and under pipefail a diff it cut off would count as no match
    TEXT="$(git -C "${SCRATCH}/repo" diff --cached; echo "${SUMMARY}")"
    grep -qiE \
        '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{22,}|xox[abprs]-[A-Za-z0-9-]+|sk-(ant-|proj-)?[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{35}|[rs]k_live_[0-9A-Za-z]{16,}|(password|secret|token|api[_-]?key)[^[:alnum:][:space:]]?[[:space:]]*[:=][[:space:]]*[^[:space:]]{8,}' <<< "${TEXT}"
}

# Print the value of a "KEY: value" line from the draft's output, as one line of at most 200 characters
draft_field() {
    sed -n "s/^${1}: //p" <<< "${DRAFT}" | head -1 | tr -d '\r' | cut -c1-200
}

# Commit the rule, push its branch and open a draft PR, its body following the repo's PR template
open_pr() {
    local WT="${SCRATCH}/repo" BODY="${SCRATCH}/body.md"
    # set -e is off in a function called with ||, so each step returns on failure itself
    git -C "${WT}" switch -q -c "${BRANCH}" || return 1
    git -C "${WT}" add -A src/claude/rules || return 1
    git -C "${WT}" commit -q -m "feat(rules): add a rule from feedback notes that passed an a/b check" || return 1
    git -C "${WT}" push -q origin "${BRANCH}" || return 1
    cat > "${BODY}" << EOF
# :pencil2: Pull Request Summary

- Adds one rule, drafted unattended by the claude-kaizen nightly job: ${SUMMARY}.
- No one has checked it yet, so check it against the [evaluation criteria](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/design_principles/02_evaluation_criteria.md) before marking this PR ready.

## :thinking: Why Is This Change Needed?

- It corrects something recorded in ${NEW_NOTES} recent feedback notes, and passed an A/B check.

## :hammer_and_wrench: Type of PR Change

- [x] :sparkles: **Feature**: Adds new functionality.

## :traffic_light: Risk Level

- [x] \`medium-risk\`: changes something others use, but a revert fully undoes it, such as a new column or a fix to one model.

## :microscope: How Has This Been Tested?

- Checked: \`make evals RULES=1 CASE=${CASE}\` → Result: ${RESULT}.
EOF
    (cd "${WT}" && gh pr create --draft --base main --head "${BRANCH}" \
        --title "feat(rules): add a rule from feedback notes that passed an a/b check" --body-file "${BODY}")
}

#=======================================================================
# Main script logic
#=======================================================================
print_section_header "${DEBUG}" "Script execution started."

# creating the new folder here would stop make install moving the old logs into it, so the run would forget past rejections
if [[ -d "${CONFIG_DIR}/_claude_kaizen" && ! -e "${KAIZEN_DIR}" ]]; then
    log_message "${ERROR}" "Run make install first, to move _claude_kaizen to _skill_data/claude_kaizen."
    exit 1
fi
mkdir -p "${KAIZEN_DIR}/locks"
# mkdir is atomic, and the lock stays, so a second start the same day exits even after the first has finished
mkdir "${KAIZEN_DIR}/locks/nightly_${TODAY}" 2> /dev/null || finish already_ran

[[ -d "${MEMORY_DIR}" ]] || finish no_notes_folder
# count only the notes newer than the last completed run
if [[ -f "${KAIZEN_DIR}/runs.log" ]]; then
    NEW_NOTES="$(find "${MEMORY_DIR}" -maxdepth 1 -name 'feedback_*.md' -newer "${KAIZEN_DIR}/runs.log" 2> /dev/null | wc -l | tr -d ' ')"
else
    NEW_NOTES="$(find "${MEMORY_DIR}" -maxdepth 1 -name 'feedback_*.md' 2> /dev/null | wc -l | tr -d ' ')"
fi
(( NEW_NOTES >= THRESHOLD )) || finish too_few_notes "notes=${NEW_NOTES}"

SCRATCH="$(mktemp -d)"
trap clean_up EXIT
git -C "${REPO}" fetch -q origin main
git -C "${REPO}" worktree add -q --detach "${SCRATCH}/repo" origin/main
# the draft gets a copy of the notes, since --add-dir also allows edits, so a note can't rewrite the others
cp -R "${MEMORY_DIR}" "${SCRATCH}/notes"

# headless, with only these four tools and no connectors, so the draft can only read the worktree and the notes, and edit
# rules: --allowedTools approves those edits, and any other edit or read needs a prompt no one is there to answer
# the permission mode is set, since a user's own default, such as plan mode, could stop every edit or allow any
# --add-dir needs its =, or it takes the prompt as a second folder
# perl's alarm sets a wall-clock limit, since macOS has no timeout command, and a run it stops exits 142
DRAFT="$(cd "${SCRATCH}/repo" && perl -e 'alarm shift; exec @ARGV' "${DRAFT_SECONDS}" \
    claude -p --max-turns "${DRAFT_TURNS}" --permission-mode default --tools "${DRAFT_TOOLS}" \
    --allowedTools "Edit(/src/claude/rules/**)" --strict-mcp-config --add-dir="${SCRATCH}/notes" \
    "Follow the Unattended section of src/claude/skills/_claude_skills/claude-kaizen/SKILL.md. The feedback notes are in ${SCRATCH}/notes.")" \
    || { [[ "$?" -eq 142 ]] && finish timed_out; finish draft_failed; }
CASE="$(draft_field CASE)"
SUMMARY="$(draft_field SUMMARY)"
NOTES="$(draft_field NOTES)"
if [[ -z "${CASE}" || "${CASE}" == none ]]; then
    log_run 0 0
    finish no_candidate
fi
# the case name reaches grep and make, so accept only the repo's snake_case names
[[ "${CASE}" =~ ^[a-z0-9_]+$ ]] || finish bad_case_name

# the draft may only touch rules and their cases, so anything else is discarded unrun
CHANGED="$(git -C "${SCRATCH}/repo" status --porcelain | cut -c4-)"
[[ -n "${CHANGED}" ]] || finish no_edits
grep -qv '^src/claude/rules/' <<< "${CHANGED}" && finish unexpected_edits

EVAL="$(cd "${SCRATCH}/repo" && make evals RULES=1 CASE="${CASE}")" || finish eval_failed
# || true, since a grep with no match would end the script under pipefail before it logs
RESULT="$(grep "^${CASE} " <<< "${EVAL}" | sed 's/^[^:]*: //' | tail -1 || true)"
VERDICT="$(sed -nE 's/.*, (helps|no effect|hurts|inconclusive) \(p = .*/\1/p' <<< "${RESULT}")"
[[ -n "${VERDICT}" ]] || finish eval_failed

case "${VERDICT}" in
    helps)
        # the prompt's privacy rule is the first guard, and this check stops a known shape before it's pushed
        looks_leaky && { log_run 1 0; finish leak_suspected "case=${CASE}"; }
        log_run 1 1
        open_pr > /dev/null || finish pr_failed "case=${CASE}"
        ;;
    "no effect" | hurts)
        log_run 1 0
        echo "- ${TODAY} · ${SUMMARY} · ${RESULT} · notes: ${NOTES}" >> "${KAIZEN_DIR}/rejections.md"
        ;;
    *)
        log_run 1 0
        ;;
esac
finish "${VERDICT// /_}" "case=${CASE}"

# finish exits on every path above, so this line only keeps the template's shape
# shellcheck disable=SC2317  # unreachable by design, as the comment above says
print_section_header "${DEBUG}" "Script execution completed." && echo
