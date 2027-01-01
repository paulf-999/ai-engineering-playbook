#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Stop hook that sends Claude back, up to 3 times a turn, to run the repo's done checks when files it edited
#              this session, committed or not, have changed since the session started, unless every command CLAUDE.md's
#              Done means line names has already passed since its last edit
#              Markdown edits don't count, since they rarely break a check, and a repo's CI can still catch one
#              It stays quiet in a repo with no CLAUDE.md, since only a CLAUDE.md says which checks define done
# Usage: registered in settings.json by make install; Claude Code pipes the hook's JSON input to stdin

# This hook doesn't source shell_utils.sh: Claude Code reads its stderr and exit code, so it must print nothing else

#=======================================================================
# Variables
#=======================================================================

# exit code 2 tells Claude Code not to stop yet, and shows stderr to Claude
BLOCK=2
# after this many blocks in a turn, Claude may finish and the user is told, so a check that can't pass doesn't loop forever
MAX_BLOCKS=3
# one fingerprint file per session and worktree, of the changes already checked or given up on, so they aren't asked about
# again, and one file per session counting the turn's blocks
STATE_DIR="${TMPDIR:-/tmp}/claude_done_checks"
# jq helpers: whether a call is an edit tool's, and whether a Bash call's command names a file, by its full path or its path
# from the repo's root if it ran there, or started there and its cd is unclear, so app.py isn't found in lib/app.py or app.py.bak
# folder is where a command's text so far has moved to with cd, or null if that can't be followed
# in_root is whether $root, of all the worktrees in $roots, is a path's nearest, leaving out removed ones in the main folder
# a script, wildcard or path from another folder that never spells the file out goes unseen
# bare is a command without its heredoc bodies, quoted text and comments, which may only mention a check
# runs lists the text after each run of a check in $root, where the check must start a command, after any path, variables or
# wrapper such as timeout 60
# trusted is whether no later pipe can hide the check failing, as pipefail was set first or there's no such pipe
# hides is whether the text after a check can hide it failing: a lone &, or a ;, new line or || with a command after it
# it first swaps any (...) opened after the check for a _, and joins lines that a \, && or | carries on
# shellcheck disable=SC2016  # the $ names are jq's
JQ_HELPERS='
    def edit_tool: .name | test("^(Edit|MultiEdit|Write|NotebookEdit)$");
    def folder($cwd): reduce (gsub("\\([^()]*\\)"; "")
            | scan("(?:^|[;&|({\n]|\\b(?:do|then|else)\\s)\\s*cd\\s+([^\\s;&|()]*)")[0]) as $to ($cwd;
        if $to | test("^(-|$)|[$`~*]") then null elif $to[:1] == "/" then $to elif . then . + "/" + $to else null end)
        | if . then reduce (split("/")[] | select(. != "" and . != ".")) as $part ([];
            if $part == ".." then .[:-1] else . + [$part] end) | "/" + join("/") else null end;
    def in_root: . != null and (. as $path | [$roots | split("\n")[] | select(. as $r | $path + "/" | startswith($r + "/"))]
        | max_by(length) == $root) and (startswith($root + "/.claude/worktrees/") | not);
    def escaped: gsub("(?<c>[^\\w/])"; "\\\(.c)");
    def names($file): .cwd as $cwd | .input.command // "" | contains($file) and (. as $text | any(
        match("(?:^|[^\\w./-])(" + ($root | escaped) + "/)?(?:\\./)?" + ($file | escaped) + "(?:$|[^\\w.-])"; "g");
        .captures[0].string != null or ($text[:.offset] | folder($cwd) // $cwd) == $root));
    def bare: gsub("<<-?\\s*[\"\u0027]?(?<end>\\w+)[\"\u0027]?(?<rest>[^\n]*)\n([^\n]*\n)*?\\s*\\k<end>(?=\n|$)"; .rest)
        | gsub("\"(\\\\[\\s\\S]|[^\"\\\\])*\"|\u0027[^\u0027]*\u0027|(?<![^\\s;])#[^\n]*"; "");
    def check_at($check): "(?:^|[;&|({\n]|\\b(?:do|then|else)\\s)\\s*(?:\\w+=\\S*\\s+)*"
        + "(?:[\\w/]*(?:caffeinate|env|nice|time|timeout|(?:uv|poetry)\\s+run)(?:\\s+(?:[-\\d]\\S*|[A-Z]+|\\w+=\\S*))*\\s+)*"
        + "(?:[^\\s;&|]*/)?" + ($check | bare | gsub("(?<c>[^\\w ])"; "\\\(.c)")) + "(?![\\w-])";
    def runs($check): .cwd as $cwd | .bare | . as $text | [match(check_at($check); "g")
        | select($text[:.offset] | folder($cwd) | in_root) | $text[.offset + .length:]];
    def hides: until(test("\\([^()]*\\)") | not; gsub("\\([^()]*\\)"; "_"))
        | gsub("\\\\\n"; " ") | gsub("(?<joins>&&|\\|)\\s*\n\\s*"; .joins)
        | test("(?<![&>|])&(?![&>])|(;|\n|\\|\\|)\\s*[^\\s;)}]");
    def trusted($check): test("(^|[;&({\n])\\s*set\\s+-[^;&|\n]*pipefail[\\s\\S]*" + check_at($check))
        or (test(check_at($check) + "(?:[^|]|\\|\\|)*\\|(?!\\|)") | not);'

#=======================================================================
# Functions
#=======================================================================

# Print the first timestamp in the transcript at $1, to the second, or nothing if there isn't one
session_start_time() {
    jq -nr 'first(inputs | .timestamp? // empty) | sub("\\.[0-9]+Z$"; "Z")' "${1}" 2> /dev/null || true
}

# Print the commit the repo at $1 was on when the session started, at the time in $2, from git's reflog, or HEAD when that
# can't be told, so work the session has already committed still counts
session_start_commit() {
    local repo="${1}" started="${2}"
    [[ -n "${started}" ]] && git -C "${repo}" rev-parse -q --verify "HEAD@{${started}}" 2> /dev/null && return 0
    git -C "${repo}" rev-parse -q --verify HEAD
}

# Print the tool calls in the transcript at $1 as a JSON list, reading it just once as it can be large
# Each command has any $W it sets once to a plain path filled in, and the quotes after a cd removed, so folder can follow it
session_calls() {
    jq -nc '
        def plain: if contains("$") then [scan("(?:^|[;&\\s])(\\w+)=")[0]] as $all
                | reduce ($all[] | select(. as $name | $all | indices($name) | length == 1)) as $name (.;
                    (first(capture("(?:^|[;&\\s])" + $name + "=[\"\u0027]?(?<path>/[^\\s;&|\"\u0027$`]*)")) as $set
                    | gsub("\\$(" + $name + "\\b|\\{" + $name + "\\})"; $set.path)) // .) else . end
            | gsub("(?<cd>\\bcd\\s+)[\"\u0027](?<path>[^\\s\"\u0027]*)[\"\u0027]"; .cd + .path);
        [inputs | select(.type | IN("assistant", "user")) | {timestamp, cwd} + (.message.content[]? | objects)] as $items
        | (reduce ($items[] | select(.type == "tool_result")) as $result ({};
            .[$result.tool_use_id] = {failed: ($result.is_error == true), end: $result.timestamp})) as $results
        | [$items[] | select(.type == "tool_use") | {name, cwd, start: .timestamp, path: (.input.file_path // .input.notebook_path),
            input: (.input | {run_in_background, command: (.command // "" | strings | plain)})} + $results[.id]]' "${1}" 2> /dev/null
}

# Print the files in the repo at $1 that differ from the commit in $3, committed or not, plus new untracked ones, keeping
# only those the calls in $2 show this session editing or naming in a Bash command, as paths from the repo's root
# A command that only reads a file still names it, since the transcript can't tell reading from editing, so a file only named
# is left out if it last changed before the session started, at the time in $4
# --no-renames lists a renamed file's old path too, which counts as deleted, since a rename keeps the file's modified time
# With no readable transcript it prints them all, so the hook falls back to firing on any change
session_changes() {
    local root="${1}" calls="${2}" start="${3}" started="${4}" changed named
    changed="$(git -C "${root}" diff "${start}" --name-only --no-renames; git -C "${root}" ls-files --others --exclude-standard)"
    [[ -n "${calls}" ]] || { echo "${changed}"; return 0; }
    named="$(jq -r --arg root "${root}" --arg roots "${ROOTS}" --arg changed "${changed}" "${JQ_HELPERS}"'
        . as $calls | $changed | split("\n")[] | select(test("[^/]$")) | . as $file
        | select(any($calls[]; (edit_tool and .path == $root + "/" + $file) or names($file)))' <<< "${calls}" 2> /dev/null || true)"
    [[ -n "${named}" ]] || return 0
    jq -r --arg root "${root}" --arg named "${named}" --arg started "${started}" \
        --argjson modified "$(modified_times "${root}" "${named}")" "${JQ_HELPERS}"'
        . as $calls | ($started | try fromdateiso8601 catch 0) as $started | $named | split("\n")[] | . as $file
        | select(($modified[$file] // $started) >= $started
            or any($calls[]; edit_tool and .path == $root + "/" + $file))' <<< "${calls}" 2> /dev/null || true
}

# Print the first 3 files listed in $1, and how many more there are, so the user can see why the checks are asked for
name_files() {
    awk 'NR <= 3 {names = names (NR > 1 ? ", " : "") $0} END {print names (NR > 3 ? " and " NR - 3 " more" : "")}' <<< "${1}"
}

# Print a fingerprint of the files listed in $2, from the repo at $1, by their content, so committing them changes nothing
fingerprint() {
    local root="${1}" file
    while IFS= read -r file; do
        echo "${file} $(git -C "${root}" hash-object -- "${file}" 2> /dev/null || echo deleted)"
    done <<< "${2}" | sort -u | git hash-object --stdin
}

# Print a JSON object of when each file listed in $2, from the repo at $1, last changed, in seconds since 1970, leaving out
# deleted files
modified_times() {
    local root="${1}" file
    while IFS= read -r file; do
        jq -n --arg file "${file}" --argjson time "$(date -r "${root}/${file}" +%s 2> /dev/null || echo null)" \
            '{($file): $time} | select($time != null)'
    done <<< "${2}" | jq -s 'add // {}'
}

# Print the commands the CLAUDE.md in the repo at $1 names in backticks on its Done means line, one per line
# A one-word name, such as `pytest`, is skipped, since it may be a file's
done_commands() {
    # shellcheck disable=SC2016  # the backticks are literal, matching CLAUDE.md's inline code
    cat "${1}/CLAUDE.md" "${1}/.claude/CLAUDE.md" 2> /dev/null | grep -i 'done means' | grep -o '`[^`]*`' | tr -d '`' | grep ' ' || true
}

# Succeed when the calls in $2 show that every command the CLAUDE.md in the repo at $1 names in backticks on its Done
# means line, such as `make test`, ran in that repo after this session's last edit there, including to the files listed in
# $3, and that the latest run of each didn't fail, so passed checks aren't asked for again
# A Bash call counts as an edit here when it names a file that last changed while the call ran, so committing a checked
# file, or a later git pull that rewrites it, doesn't count
# An edit is missed when it follows the check in the same call, or when something else has since rewritten the file
# It goes by the call's exit code, so a check with a pipe after it counts only if the call sets pipefail
# A check whose failure a later command could hide, such as in `make test; git status`, doesn't count, even after set -e,
# since zsh ignores it in the && chain Claude Code runs each command in
# A background run doesn't count, since its call succeeds before the command has finished
checks_passed_since_last_edit() {
    local root="${1}" calls="${2}" commands
    commands="$(done_commands "${root}")"
    [[ -n "${calls}" && -n "${commands}" ]] || return 1
    jq -e --arg root "${root}" --arg roots "${ROOTS}" --arg commands "${commands}" \
        --argjson modified "$(modified_times "${root}" "${3}")" "${JQ_HELPERS}"'
        def seconds: sub("\\.[0-9]+Z$"; "Z") | fromdateiso8601;
        to_entries as $calls
        | ([$calls[] | select(.value | edit_tool and (.path | in_root) and (.path | endswith(".md") | not)) | .key] | max // -1) as $last_edit
        | ([$calls[] | select(.value.start != null and .value.end != null) | .value as $call
            | select(any($modified | to_entries[]; .key as $file | .value >= ($call.start | seconds)
                and .value <= ($call.end | seconds) and ($call | names($file)))) | .key] | max // -1) as $last_shell_edit
        | [$calls[] | select(.key > $last_edit and .key >= $last_shell_edit) | .value
            | select(.name == "Bash" and .input.run_in_background != true)] as $runs
        | [$commands | split("\n")[] as $command
            | [$runs[] | .bare = (.input.command // "" | bare) | .after = (runs($command) | last) | select(.after)]
            | last | . != null and .failed != true and (.bare | trusted($command)) and (.after | hides | not)]
        | all' <<< "${calls}" > /dev/null 2>&1
}

#=======================================================================
# Main script logic
#=======================================================================

# without jq the input can't be read, so allow the stop rather than block every one
command -v jq > /dev/null || exit 0

INPUT="$(cat)"
# the session id names a file, so keep only characters safe in a path
SESSION="$(jq -r '.session_id // empty' <<< "${INPUT}" 2> /dev/null | tr -cd 'A-Za-z0-9_-' || true)"
REPO="$(jq -r '.cwd // empty' <<< "${INPUT}" 2> /dev/null || true)"
[[ -n "${SESSION}" && -n "${REPO}" ]] || exit 0
ROOT="$(git -C "${REPO}" rev-parse --show-toplevel 2> /dev/null)" || exit 0

# stop_hook_active is true once a stop hook has sent Claude back this turn, so any other stop starts the count again
BLOCKS_FILE="${STATE_DIR}/${SESSION}_blocks"
BLOCKS=0
if [[ "$(jq -r '.stop_hook_active // false' <<< "${INPUT}")" == "true" ]]; then BLOCKS="$(cat "${BLOCKS_FILE}" 2> /dev/null || echo 0)"; fi

TRANSCRIPT="$(jq -r '.transcript_path // empty' <<< "${INPUT}" 2> /dev/null || true)"
CALLS="" STARTED="" UNCHECKED=""
# a transcript that can't be parsed says nothing about what this session changed
if [[ -r "${TRANSCRIPT}" ]]; then CALLS="$(session_calls "${TRANSCRIPT}")" || exit 0; STARTED="$(session_start_time "${TRANSCRIPT}")"; fi
# git's list leaves out the current folder in a submodule
ROOTS="$({ echo "${ROOT}"; git -C "${ROOT}" worktree list --porcelain | sed -n 's/^worktree //p'; } | sort -u)"
while IFS= read -r WORKTREE; do
    # skip a worktree this session's calls never mention, as it can't have changed it
    [[ "${WORKTREE}" == "${ROOT}" || "${CALLS}" == *"${WORKTREE##*/}"* ]] || continue
    # a repo with no CLAUDE.md names no done checks, so sending Claude back would only ask it to guess
    [[ -f "${WORKTREE}/CLAUDE.md" || -f "${WORKTREE}/.claude/CLAUDE.md" ]] || continue
    # a repo with no commits yet has nothing to compare with
    START="$(session_start_commit "${WORKTREE}" "${STARTED}")" || continue
    # work pulled from origin's main branch has already been merged, so start after it
    MERGED="$(git -C "${WORKTREE}" merge-base HEAD origin/HEAD 2> /dev/null || true)"
    [[ -z "${MERGED}" ]] || git -C "${WORKTREE}" merge-base --is-ancestor "${MERGED}" "${START}" || START="${MERGED}"
    # changes another session made aren't this session's to check
    CHANGES="$(session_changes "${WORKTREE}" "${CALLS}" "${START}" "${STARTED}" | grep -v '\.md$' || true)"
    [[ -n "${CHANGES}" ]] || continue
    FINGERPRINT="$(fingerprint "${WORKTREE}" "${CHANGES}")"
    STATE_FILE="${STATE_DIR}/${SESSION}_$(git hash-object --stdin <<< "${WORKTREE}")"
    [[ "$(cat "${STATE_FILE}" 2> /dev/null || true)" == "${FINGERPRINT}" ]] && continue
    if ! checks_passed_since_last_edit "${WORKTREE}" "${CALLS}" "${CHANGES}"; then
        UNCHECKED+="${WORKTREE}"$'\n'"  changed: $(name_files "$(sort -u <<< "${CHANGES}")")"$'\n'
        # with no command to look for, no run could satisfy this hook, so one block is enough
        [[ "${BLOCKS}" -ge "${MAX_BLOCKS}" || -z "$(done_commands "${WORKTREE}")" ]] || continue
    fi
    mkdir -p "${STATE_DIR}"
    printf '%s\n' "${FINGERPRINT}" > "${STATE_FILE}"
done <<< "${ROOTS}"
[[ -n "${UNCHECKED}" ]] || exit 0

if [[ "${BLOCKS}" -ge "${MAX_BLOCKS}" ]]; then
    jq -n --arg folders "${UNCHECKED%$'\n'}" --arg max "${MAX_BLOCKS}" '{systemMessage: ("⚠️ Claude was sent back " + $max
        + " times, but hasn\u0027t shown that every check passes since its changes in:\n" + $folders)}'
    exit 0
fi
mkdir -p "${STATE_DIR}"
echo "$((BLOCKS + 1))" > "${BLOCKS_FILE}"

echo "You changed files in these folders, and the checks haven't all passed since, so cd into each:"$'\n'"${UNCHECKED}" \
    "Before finishing, run every check this repo's CLAUDE.md says defines done, such as its test command," \
    "and report what they showed. If you pipe a check, start the command with 'set -o pipefail' and join checks with" \
    "'&&', since a check doesn't count if a pipe, ';', '||', '&' or a new line after it could hide its failure." \
    "If none apply, say so." >&2
exit "${BLOCK}"
