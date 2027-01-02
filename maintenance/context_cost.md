# 💰 Context Cost

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** how many tokens the global Claude config adds to every session, and to the tasks that need more, estimated as characters ÷ 4, leaving out HTML comments, which Claude Code strips.

This page belongs to the repo's maintenance records. `make context_cost` writes it from `src/claude/` and prints every file's tokens in the terminal, and a pre-commit hook rewrites and stages it when a commit changes `src/claude/`, so don't edit the tables by hand.

- 🔒 **Every Session:** counts towards the [always-on budget](../docs/target_architecture/architecture/_budget_and_guards.md#-always-on-budget), which also counts this repo's own `CLAUDE.md`.
- 👤 **Every Session, If Opted In:** preferences, which load in every session once `make install PREFERENCES=1` adds them, and never in a one-repo install. The budget check always counts them, the worst case.
- 📂 **Path-Scoped Rules:** loads only once Claude opens a file that matches one of its globs.
- 💤 **On Demand:** loads only when Claude follows a pointer to it.

## 🔒 Every Session

| # | File | Tokens |
|---|---|---|
| 1 | `CLAUDE.md` | ~525 |
| 2 | `agents/core/code-reviewer/AGENT.md` (description) | ~43 |
| 3 | `agents/core/technical-writer/AGENT.md` (description) | ~27 |
| 4 | `rules/always_on/01_standards/ai_sdlc_workflow.md` | ~815 |
| 5 | `rules/always_on/01_standards/behaviour.md` | ~595 |
| 6 | `rules/always_on/01_standards/naming_standards.md` | ~239 |
| 7 | `rules/always_on/01_standards/security.md` | ~246 |
| 8 | `skills/_atlassian_skills/confluence-create-page/SKILL.md` (description) | ~44 |
| 9 | `skills/_atlassian_skills/jira-create-issue/SKILL.md` (description) | ~34 |
| 10 | `skills/_git_skills/git-create-pr/SKILL.md` (description) | ~29 |
| 11 | `skills/_git_skills/git-review-pr/SKILL.md` (description) | ~37 |
| | **Subtotal** | **~2638** |

## 👤 Every Session, If Opted In

| # | File | Tokens |
|---|---|---|
| 1 | `rules/always_on/02_preferences/claude_output_format.md` | ~227 |
| 2 | `rules/always_on/02_preferences/claude_pr_review.md` | ~70 |
| 3 | `rules/always_on/02_preferences/claude_working_files.md` | ~234 |
| 4 | `rules/always_on/02_preferences/claude_working_habits.md` | ~166 |
| 5 | `rules/always_on/02_preferences/claude_writing_style.md` | ~273 |
| 6 | `skills/_claude_skills/claude-capture-session-prompts/SKILL.md` (description) | ~39 |
| 7 | `skills/_claude_skills/claude-daily-focus/SKILL.md` (description) | ~0 |
| 8 | `skills/_claude_skills/claude-kaizen/SKILL.md` (description) | ~0 |
| | **Subtotal** | **~1009** |

## 💤 Only When Needed

| Load type | Files | Tokens |
|---|---|---|
| 📂 Path-scoped rules, with matching files | 27 | ~13600 |
| 💤 On demand, via a pointer | 99 | ~76000 |
