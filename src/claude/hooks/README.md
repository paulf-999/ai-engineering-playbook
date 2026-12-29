# 🪝 Hooks

**Purpose:** scripts Claude Code runs at set points in a session, to enforce or flag what a rule alone can't.

| File | Rule | What it does |
|---|---|---|
| ✅ [`hook_enforcement_done_checks.sh`](ai_sdlc_workflow/hook_enforcement_done_checks.sh) | [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md) | Enforces the Feedback loop step in [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md): when Claude stops after changing files this session, committed or not, sends it back once to run the checks the repo's `CLAUDE.md` says define done, unless every one has passed since its last edit. It tests each worktree of the repo this session changed, and a check counts only for the worktree it ran in. A changed file counts when a shell command names it, though after the checks pass, only if the file changed while the command ran. A check counts only if it ran, not if a command just mentions it, and a check with a pipe after it, such as `make test \| tail`, only if the command sets `pipefail`, so the pipe can't hide a failure |
| 📋 [`hook_enforcement_plan_sections.sh`](ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md) | Enforces the Intent and Spec steps in [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md): before Claude exits plan mode, blocks a long plan that has no Intent or Spec heading, and says the Executive Summary comes first |
| 🔍 [`hook_enforcement_plan_review.sh`](ai_sdlc_workflow/hook_enforcement_plan_review.sh) | [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md) | Checks the plan layout in [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md): before Claude exits plan mode, has a cold `claude -p --safe-mode` reviewer score a long plan's Intent, Spec, Plan, writing style and decisions, which the Executive Summary lists, and blocks when decisions is below 10/10, or any other theme but writing style below 8/10, for up to 2 rounds per plan, sending Claude to ask you about decisions findings. A plan that passes, or runs out of rounds, shows you any findings left, including writing style ones, which never block. It lets a plan through if the reviewer fails or takes over 60 seconds, shows a status message while it runs, then each outcome with any scores, in the conversation for a block and in the approval dialog otherwise, and logs each outcome to `plan_reviews.log` in the project's memory folder |
| 🌳 [`hook_enforcement_worktree_edits.sh`](git/hook_enforcement_worktree_edits.sh) | [`git.md`](../rules/on_demand/01_standards/git.md) | Enforces the Worktrees bullet in [`git.md`](../rules/on_demand/01_standards/git.md): blocks a session's first edit in a repo's main folder once, so Claude moves into its own worktree when another session may share it |
| ⏰ [`hook_notification_long_turn.sh`](session/hook_notification_long_turn.sh) | None | Shows one pop-up, on macOS or WSL, when a Claude turn passes 10 minutes, starting again from zero once you answer a question or plan. It needs Claude Code 2.1.335 or later, and the WSL window is untested on a real Windows machine |

## 🤖 Why the Plan Review Isn't an Agent

The plan review stays a hook, with no dedicated agent, for these reasons:

- 🪝 **Always Fires:** the hook runs on every long plan, whereas an agent runs only when Claude calls it.
- 🙈 **Blind:** the hook fixes the reviewer's prompt, whereas Claude writes an agent's brief and can prime it.
- 👯 **One Rubric:** an agent would still need the hook to block and log, giving the rubric two homes.
- 🔄 **Revisit If:** on-demand reviews, or reviewers that read the repo, are wanted.
