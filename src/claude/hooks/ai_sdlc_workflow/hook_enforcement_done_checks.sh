#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Stop hook that sends Claude back once to run the repo's done checks when files it edited this session,
#              committed or not, have changed since the session started, unless a command CLAUDE.md names has already
#              passed since its last edit
#              It stays quiet in a repo with no CLAUDE.md, since only a CLAUDE.md says which checks define done
# Usage: registered in settings.json by make install; Claude Code pipes the hook's JSON input to stdin

# This hook doesn't source shell_utils.sh: Claude Code reads its stderr and exit code, so it must print nothing else

#=======================================================================
# Variables
#=======================================================================

# exit code 2 tells Claude Code not to stop yet, and shows stderr to Claude
BLOCK=2
# one fingerprint file per session, so each session is nudged only when its changes move on
STATE_DIR="${TMPDIR:-/tmp}/claude_done_checks"

#=======================================================================
# Functions
#=======================================================================

# Print the commit the repo at $1 was on when the session in the transcript at $2 started, from git's reflog, or HEAD when
# that can't be told, so work the session has already committed still counts
session_start_commit() {
    local repo="${1}" transcript="${2}" started
    started="$(jq -nr 'first(inputs | .timestamp? // empty) | sub("\\.[0-9]+Z$"; "Z")' "${transcript}" 2> /dev/null || true)"
    [[ -n "${started}" ]] && git -C "${repo}" rev-parse -q --verify "HEAD@{${started}}" 2> /dev/null && return 0
    git -C "${repo}" rev-parse -q --verify HEAD
}

# Print the files in the repo at $1 that differ from the commit in $3, committed or not, plus new untracked ones, keeping
# only those the transcript at $2 shows this session editing, as paths from the repo's root
# With no readable transcript it prints them all, so the hook falls back to firing on any change
session_changes() {
    local root="${1}" transcript="${2}" start="${3}" changed edited
    changed="$(git -C "${root}" diff "${start}" --name-only; git -C "${root}" ls-files --others --exclude-standard)"
    [[ -r "${transcript}" ]] || { echo "${changed}"; return 0; }
    edited="$(jq -r --arg root "${root}/" 'select(.type == "assistant") | .message.content[]? | select(.type == "tool_use")
        | select(.name | test("^(Edit|MultiEdit|Write|NotebookEdit)$"))
        | .input.file_path // .input.notebook_path // empty | ltrimstr($root)' "${transcript}" 2> /dev/null || true)"
    [[ -n "${edited}" ]] || return 0
    grep -Fx -f <(echo "${edited}") <<< "${changed}" || true
}

# Print a fingerprint of the files listed in $2, from the repo at $1, by their content, so committing them changes nothing
fingerprint() {
    local root="${1}" file
    while IFS= read -r file; do
        echo "${file} $(git -C "${root}" hash-object -- "${file}" 2> /dev/null || echo deleted)"
    done <<< "${2}" | sort -u | git hash-object --stdin
}

# Succeed when the transcript at $2 shows a Bash call, after this session's last edit, that ran a command the CLAUDE.md in
# the repo at $1 names in backticks on its Done means line, such as `make test`, and the latest run of each one it ran
# didn't fail, so passed checks aren't asked for again
# It goes by the call's exit code, so a failure hidden by a pipe, such as `make test | tail`, still counts as passed, and
# so does a call that only mentions the command, such as a grep for it
# A background run doesn't count, since its call succeeds before the command has finished
checks_passed_since_last_edit() {
    local root="${1}" transcript="${2}" commands
    [[ -r "${transcript}" ]] || return 1
    # shellcheck disable=SC2016  # the backticks are literal, matching CLAUDE.md's inline code
    commands="$(cat "${root}/CLAUDE.md" "${root}/.claude/CLAUDE.md" 2> /dev/null | grep -i 'done means' | grep -o '`[^`]* [^`]*`' | tr -d '`' || true)"
    [[ -n "${commands}" ]] || return 1
    jq -ne --arg commands "${commands}" '[inputs] as $lines
        | [$lines[] | select(.type == "user") | .message.content[]? | select(.type? == "tool_result" and .is_error == true)
            | .tool_use_id] as $failed
        | [$lines[] | select(.type == "assistant") | .message.content[]? | select(.type == "tool_use")] as $calls
        | ([$calls | to_entries[] | select(.value.name | test("^(Edit|MultiEdit|Write|NotebookEdit)$")) | .key] | max // -1)
            as $last_edit
        | [$calls[$last_edit + 1:][] | select(.name == "Bash" and .input.run_in_background != true)] as $runs
        | [$commands | split("\n")[] as $command
            | [$runs[] | select(.input.command // "" | contains($command))] | last // empty
            | .id as $id | any($failed[]; . == $id) | not]
        | length > 0 and all' "${transcript}" > /dev/null 2>&1
}

#=======================================================================
# Main script logic
#=======================================================================

# without jq the input can't be read, so allow the stop rather than block every one
command -v jq > /dev/null || exit 0

INPUT="$(cat)"
# while a stop hook is already keeping Claude going, blocking again would loop
[[ "$(jq -r '.stop_hook_active // false' <<< "${INPUT}" 2> /dev/null || true)" == "true" ]] && exit 0
# the session id names a file, so keep only characters safe in a path
SESSION="$(jq -r '.session_id // empty' <<< "${INPUT}" 2> /dev/null | tr -cd 'A-Za-z0-9_-' || true)"
REPO="$(jq -r '.cwd // empty' <<< "${INPUT}" 2> /dev/null || true)"
[[ -n "${SESSION}" && -n "${REPO}" ]] || exit 0
ROOT="$(git -C "${REPO}" rev-parse --show-toplevel 2> /dev/null)" || exit 0
# a repo with no CLAUDE.md names no done checks, so sending Claude back would only ask it to guess
[[ -f "${ROOT}/CLAUDE.md" || -f "${ROOT}/.claude/CLAUDE.md" ]] || exit 0

TRANSCRIPT="$(jq -r '.transcript_path // empty' <<< "${INPUT}" 2> /dev/null || true)"
# a repo with no commits yet has nothing to compare with
START="$(session_start_commit "${ROOT}" "${TRANSCRIPT}")" || exit 0
# changes another session made aren't this session's to check
CHANGES="$(session_changes "${ROOT}" "${TRANSCRIPT}" "${START}")"
[[ -n "${CHANGES}" ]] || exit 0
FINGERPRINT="$(fingerprint "${ROOT}" "${CHANGES}")"
STATE_FILE="${STATE_DIR}/${SESSION}"
[[ "$(cat "${STATE_FILE}" 2> /dev/null || true)" == "${FINGERPRINT}" ]] && exit 0
mkdir -p "${STATE_DIR}"
printf '%s\n' "${FINGERPRINT}" > "${STATE_FILE}"
# saved first, so changes whose checks passed aren't asked about again after a later edit elsewhere
checks_passed_since_last_edit "${ROOT}" "${TRANSCRIPT}" && exit 0

echo "You changed files this session, and the checks haven't passed since your last edit." \
    "Before finishing, run the checks this repo's CLAUDE.md says define done, such as its test command," \
    "and report what they showed. If none apply, say so." >&2
exit "${BLOCK}"
