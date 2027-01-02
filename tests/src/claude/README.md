# 🤖 tests/src/claude

**Purpose:** what each test of the Claude config in `src/claude/` checks, for anyone changing it.

| Test | What it checks |
|---|---|
| 🗂️ [hooks/ai_sdlc_workflow/test_hook_enforcement_plan_sections.py](hooks/ai_sdlc_workflow/test_hook_enforcement_plan_sections.py) | The plan sections hook blocks a plan with no Intent or Spec heading |
| 🌳 [hooks/02_preferences/test_hook_enforcement_worktree_edits.py](hooks/02_preferences/test_hook_enforcement_worktree_edits.py) | The worktree edits hook blocks a session's first edit in a repo's main folder once, and never one in a worktree |
| 📐 [test_rules_structure.py](test_rules_structure.py) | Every rule file under `src/claude/rules/` meets the rule template's structural gates |
| 🔗 [test_skill_file_paths.py](skills/test_skill_file_paths.py) | Each `references/` and `scripts/` file a skill names is in the skill's folder |
| 🌐 [test_skill_domains.py](skills/test_skill_domains.py) | Every skill's folder and frontmatter name start with a known domain, such as `git-` |
| 🌱 [test_skill_maturity.py](skills/test_skill_maturity.py) | Every skill's contract states a valid maturity, and its group's index shows the same one |
| 🔎 [test_git_review_pr_comment_lookup.py](skills/_git_skills/git-review-pr/test_git_review_pr_comment_lookup.py) | `git-review-pr` finds only the user's own earlier review of the same PR, in the current or older comment format |
| 🔐 [test_git_review_pr_secret_check.py](skills/_git_skills/git-review-pr/test_git_review_pr_secret_check.py) | `git-review-pr`'s posting script stops a comment holding a known secret shape, naming only its line number, and posts ordinary review text |
| 🎯 [test_daily_focus.py](skills/_claude_skills/claude-daily-focus/test_daily_focus.py) | `claude-daily-focus`'s script creates only missing files, refuses a data folder inside a Git repo, logs ideas and time boxes, and gathers the brief's facts without changing a file |

## 🔎 Longer Tests

- ✅ [hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py](hooks/ai_sdlc_workflow/test_hook_enforcement_done_checks.py), the done checks hook:
  - Stops Claude once after it changes files other than markdown, by edit tool or shell command, until every check the repo names has passed in each worktree it changed.
- 🔍 [hooks/02_preferences/test_hook_enforcement_plan_review.py](hooks/02_preferences/test_hook_enforcement_plan_review.py), the plan review hook:
  - Blocks a long plan under 10/10 on decisions, or under 8/10 on any other theme but writing style.
  - Passes each plan after 2 blocks, with the findings, or if the reviewer fails.
  - Shows the reviewer what the user said, to check the agreed decisions, then tells the user and logs each outcome.
