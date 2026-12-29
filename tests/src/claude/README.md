# 🤖 tests/src/claude

**Purpose:** what each test of the Claude config in `src/claude/` checks.

| Test | What it checks |
|---|---|
| ✅ [hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py](hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py) | The done checks hook stops Claude once after it changes files, by edit tool or shell command, until every check the repo names has passed in each worktree it changed |
| 🗂️ [hooks/ai_sdlc_workflow/test_hook_enforcement_plan_sections.py](hooks/ai_sdlc_workflow/test_hook_enforcement_plan_sections.py) | The plan sections hook blocks a plan that has no Intent or Spec heading |
| 🔍 [hooks/ai_sdlc_workflow/test_hook_enforcement_plan_review.py](hooks/ai_sdlc_workflow/test_hook_enforcement_plan_review.py) | The plan review hook blocks a long plan scored under 8/10 on a theme other than writing style, or under 10/10 on decisions, passes it with the findings after 2 blocks, gives the next plan its own 2, lets a plan through when the reviewer fails, and tells the user and logs each outcome |
| 🌳 [hooks/git/test_hook_enforcement_worktree_edits.py](hooks/git/test_hook_enforcement_worktree_edits.py) | The worktree edits hook blocks a session's first edit in a repo's main folder once, and never one in a worktree |
| ⏰ [hooks/session/test_hook_notification_long_turn.py](hooks/session/test_hook_notification_long_turn.py) | The long turn hook alerts once when a turn passes the limit, and not after the turn ends or while a question or plan waits |
| 📐 [test_rules_structure.py](test_rules_structure.py) | Every rule file under `src/claude/rules/` meets the rule template's structural gates |
| 🔗 [test_skill_file_paths.py](skills/test_skill_file_paths.py) | Each `references/` and `scripts/` file a skill names is in the skill's folder |
| 🌱 [test_skill_maturity.py](skills/test_skill_maturity.py) | Every skill's contract states a valid maturity, and its group's index shows the same one |
| 🔎 [test_git_review_pr_comment_lookup.py](skills/_git_skills/git-review-pr/test_git_review_pr_comment_lookup.py) | `git-review-pr` finds the user's own earlier review of the same PR, in the current or older comment format, and no other comment |
| 🔐 [test_git_review_pr_secret_check.py](skills/_git_skills/git-review-pr/test_git_review_pr_secret_check.py) | `git-review-pr`'s posting script stops a comment holding a known secret shape, naming only its line number, and posts ordinary review text |
