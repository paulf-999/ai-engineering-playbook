#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Stop hook that sends Claude back, up to 3 times a turn, to run the checks CLAUDE.md's Done means line
#              names, unless each has passed since the newest change to the non-markdown files this session changed
#              It stays quiet in a repo with no CLAUDE.md, since only a CLAUDE.md says which checks define done
# Usage: registered in settings.json by make install; Claude Code pipes the hook's JSON input to stdin

# This hook doesn't source shell_utils.sh: Claude Code reads its stderr and exit code, so it must print nothing else

#=======================================================================
# Variables
#=======================================================================

# exit code 2 tells Claude Code not to stop yet, and shows stderr to Claude
BLOCK=2
# after this many blocks in a turn, Claude may finish and the user is told, so a failing check can't loop
MAX_BLOCKS=3
# one fingerprint file per session and worktree, of the changes already checked or given up on, and one counting blocks
STATE_DIR="${TMPDIR:-/tmp}/claude_done_checks"

#=======================================================================
# Functions
#=======================================================================

# Print the edits and commands in the transcript at $1 as a JSON list, each with its text, outcome and end time
session_calls() {
    jq -nc '
        [inputs | select(.type | IN("assistant", "user")) | {timestamp, cwd} + (.message.content[]? | objects)] as $all
        | (reduce ($all[] | select(.type == "tool_result")) as $item ({}; .[$item.tool_use_id] = $item)) as $results
        | [$all[] | select(.type == "tool_use" and (.name | test("Bash|Edit|Write"))) | $results[.id] as $result
            | {cwd, text: (.input.command // .input.file_path // .input.notebook_path // "" | tostring),
                passed: (.name == "Bash" and .input.run_in_background != true and $result.is_error != true),
                end: ($result.timestamp // "" | sub("\\.[0-9]+Z$"; "Z") | try fromdateiso8601 catch 0)}]' \
        "${1}" 2> /dev/null
}

# Print when the file at $1 last changed, in seconds since 1970, or for a deleted one, when its nearest folder did
changed_at() {
    local path="${1}"
    while [[ ! -e "${path}" ]]; do path="$(dirname "${path}")"; done
    date -r "${path}" +%s
}

# Print the non-markdown files in the repo at $1 that changed since the session started at $3, committed or not, and
# whose name is in a call in $2, so another session's changes are left out
session_changes() {
    local root="${1}" calls="${2}" started="${3}" repo=(git -C "${1}") start merged since file
    start="$("${repo[@]}" rev-parse -q --verify "HEAD@{${started:-now}}" 2> /dev/null || "${repo[@]}" rev-parse HEAD)"
    # work pulled from origin's main branch has already been merged, so start after it
    merged="$("${repo[@]}" merge-base HEAD origin/HEAD 2> /dev/null || true)"
    [[ -z "${merged}" ]] || "${repo[@]}" merge-base --is-ancestor "${merged}" "${start}" || start="${merged}"
    since="$(jq -rn --arg at "${started}" '$at | try fromdateiso8601 catch 0')"
    # --no-renames lists a renamed file's old path too, since a rename keeps the file's modified time
    { "${repo[@]}" diff "${start}" --name-only --no-renames; "${repo[@]}" ls-files --others --exclude-standard; } \
        | { grep -v -e '\.md$' -e '/$' || true; } | sort -u | while IFS= read -r file; do
            # with no readable transcript, every change counts
            [[ -z "${calls}" || "${calls}" == *"${file##*/}"* ]] || continue
            [[ "$(changed_at "${root}/${file}")" -lt "${since}" ]] || echo "${file}"
        done
}

# Print the commands the CLAUDE.md in the repo at $1 names in backticks on its Done means line, one per line
done_commands() {
    # shellcheck disable=SC2016  # the backticks are literal, and a one-word name is skipped, since it may be a file's
    cat "${1}/CLAUDE.md" "${1}/.claude/CLAUDE.md" 2> /dev/null | grep -i 'done means' | grep -o '`[^`]*`' | tr -d '`' \
        | grep ' ' || true
}

# Succeed when the calls in $2 show the latest run of every done command in the repo at $1 passed, and ended after $3
# A run belongs to the last worktree whose folder name comes before it in its command, or else to the one it started in,
# where a path inside the main folder, such as its .venv, doesn't name the main folder
# Outside a commit message, only && may follow the check, or a pipe if the command sets pipefail, as others can hide it
checks_passed() {
    local commands; commands="$(done_commands "${1}")"; [[ -n "${2}" && -n "${commands}" ]] || return 1
    jq -e --arg root "${1}" --arg roots "${ROOTS}" --arg commands "${commands}" --argjson newest "${3}" '
        ($roots | split("\n")) as $roots
        | def place($run): (.cwd // "") as $cwd
            | (.text[:.text | [match($run; "g").offset] | last] | split($roots[0] + "/") | join("")) as $text
            | ([$roots[] | {path: ., at: (if . == $roots[0] then . else "/" + (split("/") | last) end)}
                | .at |= (. as $name | $text | rindex($name)) | select(.at)] | max_by([.at, (.path | length)]) | .path)
            // ([$roots[] | select(. as $path | $cwd + "/" | startswith($path + "/"))] | max_by(length));
        def after($run): .[[match($run; "g") | .offset + .length] | last:];
        . as $calls | all($commands | split("\n")[]; . as $check
            | ("(^|[;&|(\n])\\s*(\\w+=\\S*\\s+)*" + gsub("(?<c>[^\\w ])"; "\\\(.c)") + "(?![\\w-])") as $run
            | [$calls[] | select((.text | test($run)) and place($run) == $root)] | last
            | . != null and .passed and .end >= $newest and (.text
                | test("(^|[;&(\n])\\s*set\\s+-[^;&|\n]*pipefail[\\s\\S]*" + $run) as $pipes | after($run)
                | gsub("-m\\s+(\"[^\"]*\"|\u0027[^\u0027]*\u0027)|\\\\\n|\\d?>&\\d|&>|&&\\s*"; " ")
                | if $pipes then gsub("\\|(?!\\|)"; " ") else . end
                | test("^[^|;&\n]*[;)\\s]*$")))' <<< "${2}" > /dev/null 2>&1
}

#=======================================================================
# Main script logic
#=======================================================================

# without jq the input can't be read, so allow the stop rather than block every one
command -v jq > /dev/null || exit 0
INPUT="$(cat)"
field() { jq -r --arg name "${1}" '.[$name] // empty' <<< "${INPUT}" 2> /dev/null || true; }
# the session id names a file, so keep only characters safe in a path
SESSION="$(field session_id | tr -cd 'A-Za-z0-9_-')"
REPO="$(field cwd)"
[[ -n "${SESSION}" && -n "${REPO}" ]] || exit 0
ROOT="$(git -C "${REPO}" rev-parse --show-toplevel 2> /dev/null)" || exit 0

# stop_hook_active is true once a stop hook has sent Claude back this turn, so any other stop starts the count again
BLOCKS_FILE="${STATE_DIR}/${SESSION}_blocks" BLOCKS=0
[[ "$(field stop_hook_active)" != "true" ]] || BLOCKS="$(cat "${BLOCKS_FILE}" 2> /dev/null || echo 0)"

TRANSCRIPT="$(field transcript_path)"
CALLS="" STARTED="" UNCHECKED=""
if [[ -r "${TRANSCRIPT}" ]]; then
    # a transcript that can't be parsed says nothing about what this session changed
    CALLS="$(session_calls "${TRANSCRIPT}")" || exit 0
    STARTED="$(jq -nr 'first(inputs | .timestamp? // empty) | sub("\\.[0-9]+Z$"; "Z")' "${TRANSCRIPT}")"
fi
# git lists the main folder first, and leaves out the current one in a submodule
ROOTS="$({ git -C "${ROOT}" worktree list --porcelain | sed -n 's/^worktree //p'; echo "${ROOT}"; } \
    | awk '!seen[$0]++')"
mkdir -p "${STATE_DIR}"
while IFS= read -r WORKTREE; do
    # skip a worktree this session never mentions, and a repo with no CLAUDE.md or no commits yet
    [[ "${WORKTREE}" == "${ROOT}" || "${CALLS}" == *"${WORKTREE##*/}"* ]] || continue
    [[ -f "${WORKTREE}/CLAUDE.md" || -f "${WORKTREE}/.claude/CLAUDE.md" ]] || continue
    git -C "${WORKTREE}" rev-parse -q --verify HEAD > /dev/null || continue
    CHANGES="$(session_changes "${WORKTREE}" "${CALLS}" "${STARTED}")"
    [[ -n "${CHANGES}" ]] || continue
    # fingerprint by content, so committing the files changes nothing
    FINGERPRINT="$(while IFS= read -r FILE; do
        echo "${FILE} $(git -C "${WORKTREE}" hash-object -- "${FILE}" 2> /dev/null)"
    done <<< "${CHANGES}")"
    STATE_FILE="${STATE_DIR}/${SESSION}_$(git hash-object --stdin <<< "${WORKTREE}")"
    [[ "$(cat "${STATE_FILE}" 2> /dev/null || true)" != "${FINGERPRINT}" ]] || continue
    NEWEST="$(while IFS= read -r FILE; do changed_at "${WORKTREE}/${FILE}"; done <<< "${CHANGES}" | sort -n | tail -1)"
    if ! checks_passed "${WORKTREE}" "${CALLS}" "${NEWEST}"; then
        # name only the first 3 files, and count the rest
        UNCHECKED+="${WORKTREE}"$'\n'"  changed: $(awk 'NR <= 3 {names = names (NR > 1 ? ", " : "") $0}
            END {print names (NR > 3 ? " and " NR - 3 " more" : "")}' <<< "${CHANGES}")"$'\n'
        # with no command to look for, no run could satisfy this hook, so one block is enough
        [[ "${BLOCKS}" -ge "${MAX_BLOCKS}" || -z "$(done_commands "${WORKTREE}")" ]] || continue
    fi
    printf '%s\n' "${FINGERPRINT}" > "${STATE_FILE}"
done <<< "${ROOTS}"
[[ -n "${UNCHECKED}" ]] || exit 0

if [[ "${BLOCKS}" -ge "${MAX_BLOCKS}" ]]; then
    jq -n --arg folders "${UNCHECKED%$'\n'}" --arg max "${MAX_BLOCKS}" '{systemMessage: ("⚠️ Claude was sent back "
        + $max + " times, but hasn\u0027t shown that every check passes since its changes in:\n" + $folders)}'
    exit 0
fi
echo "$((BLOCKS + 1))" > "${BLOCKS_FILE}"

echo "You changed files in these folders, and the checks haven't all passed since, so cd into each:
${UNCHECKED}" "Before finishing, run every check this repo's CLAUDE.md says defines done, such as its test command," \
    "and report what they showed. If you pipe a check, start the command with 'set -o pipefail' and join checks with" \
    "'&&', since a check doesn't count if a pipe, ';', '||', '&' or a new line after it could hide its failure." \
    "If none apply, say so." >&2
exit "${BLOCK}"
