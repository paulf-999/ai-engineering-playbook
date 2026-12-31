"""The plan text and hook input that both plan hooks' tests send."""

import json


def steps(count):
    """Return count numbered step lines, to pad a plan to a given length."""
    return "".join(f"{n}. Step {n}.\n" for n in range(1, count + 1))


def exit_plan_input(plan):
    """Return the JSON Claude Code sends a PreToolUse hook for ExitPlanMode with this plan."""
    return json.dumps({"hook_event_name": "PreToolUse", "tool_name": "ExitPlanMode", "tool_input": {"plan": plan}})
