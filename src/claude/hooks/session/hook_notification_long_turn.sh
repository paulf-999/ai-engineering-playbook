#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Hook that opens one pop-up window when a Claude turn runs past 10 minutes, not counting time spent
#              waiting for you to answer a question or plan. It never blocks, and does nothing without macOS or WSL
# Usage: registered on several events in settings.json by make install; Claude Code pipes the hook's JSON input to stdin
#        CLAUDE_LONG_TURN_SECONDS=   the limit, to try it out with a short one

# This hook prints nothing, since Claude Code adds what a UserPromptSubmit hook prints to Claude's context

#=======================================================================
# Variables
#=======================================================================

LIMIT="${CLAUDE_LONG_TURN_SECONDS:-600}"
# one file per session, holding the current timer's id, so a timer whose id has gone stays quiet
STATE_DIR="${TMPDIR:-/tmp}/claude_long_turn"

#=======================================================================
# Functions
#=======================================================================

# Show the message $1 in a window that stays until you close it, on macOS or, from WSL, Windows, passing it as data so a
# folder's name can't run as code. A window needs no permission, unlike a notification, which macOS can hide
notify() {
    local message="${1}"
    if command -v osascript > /dev/null; then
        osascript -e 'on run argv' -e 'display dialog (item 1 of argv) with title "Long Claude turn" buttons {"OK"} with icon caution' \
            -e 'end run' "${message}"
    elif command -v powershell.exe > /dev/null; then
        # 0 is no time limit, and 4144 a warning icon (48) on top of other windows (4096)
        LONG_TURN_MESSAGE="${message}" WSLENV="${WSLENV:-}:LONG_TURN_MESSAGE" powershell.exe -NoProfile -Command \
            "(New-Object -ComObject WScript.Shell).Popup(\$env:LONG_TURN_MESSAGE, 0, 'Long Claude turn', 4144)"
    fi
}

# Start a timer in the background that notifies unless the state file $1 has changed by the time it ends
start_timer() {
    local state_file="${1}" project="${2}" timer="$$_${RANDOM}"
    mkdir -p "${STATE_DIR}"
    echo "${timer}" > "${state_file}"
    # with its output redirected, Claude Code doesn't wait for it
    (
        sleep "${LIMIT}"
        [[ "$(cat "${state_file}")" == "${timer}" ]] || exit 0
        rm -f "${state_file}"
        notify "Claude is still working in ${project}."
    ) < /dev/null > /dev/null 2>&1 &
}

#=======================================================================
# Main script logic
#=======================================================================

# without jq the input can't be read
command -v jq > /dev/null || exit 0

INPUT="$(cat)"
EVENT="$(jq -r '.hook_event_name // empty' <<< "${INPUT}" 2> /dev/null || true)"
# the session id names a file, so keep only characters safe in a path
SESSION="$(jq -r '.session_id // empty' <<< "${INPUT}" 2> /dev/null | tr -cd 'A-Za-z0-9_-' || true)"
[[ -n "${EVENT}" && -n "${SESSION}" ]] || exit 0

# settings.json limits the two tool events to question and plan prompts: one runs as the prompt appears, the other once you
# answer it, though not if you reject it
case "${EVENT}" in
    UserPromptSubmit | PostToolUse) start_timer "${STATE_DIR}/${SESSION}" "$(basename "${CLAUDE_PROJECT_DIR:-${PWD}}")" ;;
    PermissionRequest | Stop | StopFailure | Interrupt | SessionEnd) rm -f "${STATE_DIR}/${SESSION}" ;;
esac
