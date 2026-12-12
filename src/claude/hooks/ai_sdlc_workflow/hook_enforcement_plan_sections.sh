#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: PreToolUse hook on ExitPlanMode that blocks a plan of 15 or more lines with no Intent or Spec heading
# Usage: registered in settings.json by make install; Claude Code pipes the hook's JSON input to stdin

# This hook doesn't source shell_utils.sh: Claude Code reads its stderr and exit code, so it must print nothing else

#=======================================================================
# Variables
#=======================================================================

# exit code 2 tells Claude Code to block the tool call and show stderr to Claude
BLOCK=2
# a plan with fewer non-blank lines than this is a small task, so it passes without the sections
MIN_PLAN_LINES=15
# a markdown heading of any level whose first word is the section name, after any emoji or bold, ignoring case
INTENT_HEADING='^#{1,6}[[:space:]]+[^[:alpha:]]*intent\b'
SPEC_HEADING='^#{1,6}[[:space:]]+[^[:alpha:]]*spec\b'

#=======================================================================
# Functions
#=======================================================================

# Print the names of the sections the plan on stdin lacks, one per line
missing_sections() {
    local plan
    plan="$(cat)"
    grep -Eiq "${INTENT_HEADING}" <<< "${plan}" || echo "Intent"
    grep -Eiq "${SPEC_HEADING}" <<< "${plan}" || echo "Spec"
}

#=======================================================================
# Main script logic
#=======================================================================

# without jq the plan can't be read, so block rather than let an unchecked plan through
if ! command -v jq > /dev/null; then
    printf '%s\n' "The plan sections hook needs jq to read the plan." \
        "Ask the user to install jq, then submit the plan again." >&2
    exit "${BLOCK}"
fi

PLAN="$(jq -r '.tool_input.plan // empty' 2> /dev/null || true)"
# no plan text means there's nothing to check
[[ -n "${PLAN}" ]] || exit 0
[[ "$(grep -c '[^[:space:]]' <<< "${PLAN}")" -ge "${MIN_PLAN_LINES}" ]] || exit 0

MISSING="$(missing_sections <<< "${PLAN}")"
[[ -z "${MISSING}" ]] && exit 0

# one short line per point, so none wraps in the terminal
printf '%s\n' "This plan has no $(paste -sd '/' - <<< "${MISSING}") heading." \
    "- Follow rules/always_on/01_standards/ai_sdlc_workflow.md." \
    "- Open the plan with an Executive Summary, then Intent, then Spec." \
    "- Submit it again." >&2
exit "${BLOCK}"
