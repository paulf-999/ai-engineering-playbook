# 🪝 Hooks

**Purpose:** scripts Claude Code runs at set points in a session, to enforce what a rule alone can't, for anyone installing or changing them. Use it to see what each one blocks, and when it lets Claude through.

| Hook | Enforces | What It Does |
|---|---|---|
| ✅ [`hook_enforcement_done_checks.sh`](ai_sdlc_workflow/hook_enforcement_done_checks.sh) | Feedback loop in [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md) | Sends Claude back to [run the repo's checks](#-done-checks) before it stops |
| 📋 [`hook_enforcement_plan_sections.sh`](ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Intent and Spec in [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md) | Before Claude exits plan mode, blocks a plan of 15 or more non-blank lines with no Intent or Spec heading, and says the Executive Summary comes first |
| 🔍 [`hook_enforcement_plan_review.sh`](02_preferences/hook_enforcement_plan_review.sh) | Plan layout in [`ai_sdlc_workflow.md`](../rules/always_on/01_standards/ai_sdlc_workflow.md) | Has a separate Claude [score longer plans](#-plan-review), and blocks weak ones |
| 🌳 [`hook_enforcement_worktree_edits.sh`](02_preferences/hook_enforcement_worktree_edits.sh) | Worktrees in [`git.md`](../rules/on_demand/01_standards/git.md) | Blocks a session's first edit in a repo's main folder once, so Claude moves into its own worktree when another session may share it |

Those in [`02_preferences/`](02_preferences/) install only with the [preferences](../README.md#-preferences).

## ✅ Done Checks

When Claude stops after changing files other than markdown, committed or not, this hook sends it back to run the checks the repo's `CLAUDE.md` says define done, unless every one has passed since its last edit. Its message names the files that triggered it.

- 🔁 **Limit:** after 3 times in a turn it lets Claude finish, and tells you which folders' checks weren't shown to pass. If `CLAUDE.md` names no check command, it sends Claude back only once.
- ⏩ **Markdown:** `.md` files never trigger it, as they rarely break a check. In this repo, GitHub still runs the tests and linters on the PR.
- 🌳 **Worktrees:** it tests each worktree of the repo this session changed, and a check counts only for the one it ran in.
- 📝 **Changed Files:** a file named in a shell command counts, unless it last changed before the session started. After the checks pass, it counts only if it changed while the command ran.
- 🧪 **Checks That Count:** the check must run, not just be mentioned. One with a pipe after it, such as `make test | tail`, counts only if the command sets `pipefail`, and one followed by `&`, or by `;`, a new line or `||` and another command, doesn't count, since each can hide a failure.

## 🔍 Plan Review

Before Claude exits plan mode, a cold `claude -p --safe-mode` reviewer scores the Intent, Spec, Plan, writing style and decisions of a plan of 30 or more non-blank lines. The Executive Summary lists the decisions.

- 🛑 **Blocks:** when decisions scores below 10/10, or any other theme but writing style below 8/10, for up to 2 rounds per plan. Claude asks you about decisions findings.
- 🗣️ **Agreed Decisions:** the reviewer reads what you said, with what Claude had just asked, to catch a listed decision you never made. If it can't, it takes the list as agreed and the approval dialog says so.
- 📤 **Findings Left:** a plan that passes, or runs out of rounds, shows you any left, including writing style ones. Claude gets the scores and findings to save with the plan's files.
- 🚪 **Lets Through:** a plan passes if the reviewer fails or takes over 60 seconds.
- 📊 **Status:** a message shows while it runs, then each outcome with any scores, in the conversation for a block and the approval dialog otherwise. Each outcome is logged to `plan_reviews.log` in the project's memory folder.

### 🤖 Why It Isn't an Agent

- 🪝 **Always Fires:** an agent runs only when Claude calls it.
- 🙈 **Blind:** the hook fixes the reviewer's prompt, whereas Claude writes an agent's brief and can prime it.
- 👯 **One Rubric:** an agent would still need the hook to block and log, giving the rubric two homes.
- 🔄 **Revisit If:** on-demand reviews, or reviewers that read the repo, are wanted.
