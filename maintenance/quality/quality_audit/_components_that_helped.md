# ✅ Components That Helped

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

The parts of this Claude Code setup that reviews found useful, with the latest evidence for each. Check here before changing or cutting one. It's the detail behind the [repo review](_repo_review.md#-component-feedback), which lists the unused ones.

**Updating:** each review adds its PR to a component's row, or adds a row. Keep rows sorted by path within each table.

## 🧪 Checks and Tests

| Component | Latest evidence | Helped in |
|---|---|---|
| [`ci.yml`](../../../.github/workflows/ci.yml) | Caught a real missing `yaml` dependency | [#308], [#300], [#264], [#246] |
| [`.pre-commit-config.yaml`](../../../.pre-commit-config.yaml) | Caught Ruff errors in 27 sessions and a stale context-cost table in about 14 | [#489], [#480] |
| [`claude_validate_always_on_budget.sh`](../../../src/sh/claude_validate_always_on_budget.sh) | Caught about 6 overruns, one needing 5 rounds of trimming | [#951], [#489], [#477], [#474], [#452], [#430], [#308], [#300], [#264], [#246], [#168] |
| [`git_validate_branch_name.sh`](../../../src/sh/git/git_validate_branch_name.sh) | Caught bad branch names in 18 sessions | [#951], [#480], [#474], [#452], [#308], [#246], [#172] |
| [`git_validate_num_file_changes.sh`](../../../src/sh/git/git_validate_num_file_changes.sh) | Flagged oversized PRs in 3 sessions | [#480], [#308] |
| [`tests/`](../../../tests/) | `make test` run often | [#474], [#308], [#246] |

## 🪝 Hooks

| Component | Latest evidence | Helped in |
|---|---|---|
| [`hook_enforcement_plan_review.sh`](../../../src/claude/hooks/02_preferences/hook_enforcement_plan_review.sh) | Sent 25 weak drafts back since 2026-12-31, and 20 of the 21 plans then passed, though it [adds rounds](_repo_review.md#-component-feedback) | [#951], [#915] |
| [`hook_enforcement_worktree_edits.sh`](../../../src/claude/hooks/02_preferences/hook_enforcement_worktree_edits.sh) | Protected another session's uncommitted changes, though it [also raises false alarms](_repo_review.md#-component-feedback) | [#951], [#489], [#480], [#474], [#452] |
| [`hook_enforcement_done_checks.sh`](../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh) | Sends Claude back to run the tests after its own edits | [#951], [#474] |
| [`hook_enforcement_plan_sections.sh`](../../../src/claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh) | Blocked 16 plans with no Intent or Spec heading since 2026-11-22 | [#951], [#915], [#489], [#480], [#477], [#474], [#452], [#308], [#300], [#264], [#246], [#172], [#168], [#161], [#149] |

## 🤖 Agents and Skills

| Component | Latest evidence | Helped in |
|---|---|---|
| [`code-reviewer`](../../../src/claude/agents/core/code-reviewer/) | Started 492 times, in 134 of 548 sessions since 2026-11-22 | [#951], [#915], [#489], [#480], [#477], [#474] |
| [`technical-writer`](../../../src/claude/agents/core/technical-writer/) | Called 370 times, in 165 of 548 sessions since 2026-11-22, the default for PR bodies and docs | [#951], [#915], [#489], [#480], [#477], [#474], [#452] |
| [`claude-kaizen`](../../../src/claude/skills/_claude_skills/claude-kaizen/) | Called 8 times by 2026-11-22, each leading to follow-up fixes, and 3 times since | [#480], [#474], [#452] |
| [`git-create-pr`](../../../src/claude/skills/_git_skills/git-create-pr/) | The main way PRs ship, used in 145 of 548 sessions since 2026-11-22 | [#951], [#915], [#489], [#480], [#477], [#474], [#452] |
| [`git-review-pr`](../../../src/claude/skills/_git_skills/git-review-pr/) | Used in 76 of 548 sessions since 2026-11-22 | [#951], [#915] |

## 📏 Rules

| Component | Latest evidence | Helped in |
|---|---|---|
| [`ai_sdlc_workflow.md`](../../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) | The plan hook sends Claude here, and plans then had the right sections | [#480], [#474], [#308], [#300], [#264], [#246], [#172], [#168], [#161], [#143] |
| [`claude_writing_style.md`](../../../src/claude/rules/always_on/02_preferences/claude_writing_style.md) | The markdown style rule, now `claude_markdown_style.md`, was read on demand in 8 to 11 sessions | [#308], [#300], [#246] |
| [`guiding_principles.md`](../../../src/claude/rules/on_demand/01_standards/claude_config/guiding_principles.md) | Opened in 31 of 548 sessions since 2026-11-22 | [#951], [#308] |
| [`claude_task_reporting.md`](../../../src/claude/rules/on_demand/01_standards/conduct/claude_task_reporting.md) | Opened in 31 of 548 sessions since 2026-11-22 | [#951], [#161] |
| [`git.md`](../../../src/claude/rules/on_demand/01_standards/git.md) | Opened in 97 of 548 sessions since 2026-11-22 | [#951], [#308], [#300], [#161], [#149] |
| [`claude_pr_review_loop.md`](../../../src/claude/rules/on_demand/02_preferences/claude_pr_review_loop.md) | Opened in 87 of 548 sessions since 2026-11-22 | [#951] |
| [`claude_saved_plans.md`](../../../src/claude/rules/on_demand/02_preferences/claude_saved_plans.md) | Opened in 136 of 548 sessions since 2026-11-22 | [#951], [#915], [#308], [#300], [#172], [#168], [#161], [#149], [#143] |
| [`code_security.md`](../../../src/claude/rules/path_scoped/01_standards/code_security.md) | Loaded in 25 of the 26 sessions since 2026-12-10 that opened a matching file | [#951], [#161] |
| [`testing.md`](../../../src/claude/rules/path_scoped/01_standards/testing.md) | Loaded in 25 of the 26 sessions since 2026-12-10 that opened a matching file | [#951], [#161] |
| [`python.md`](../../../src/claude/rules/path_scoped/style_guides/python.md) | Loaded in 13 of the 14 sessions since 2026-12-10 that opened a Python file | [#951], [#161] |

## 📚 Repo Docs

| Component | Latest evidence | Helped in |
|---|---|---|
| [`CLAUDE.md`](../../../CLAUDE.md) | Its Done means had Claude run the tests in 42 sessions and pre-commit in 40 | [#308] |
| [Portable paths](../../../docs/guides/claude/authoring_guide.md#-portable-paths) | Read about 5 times | [#161] |
| [`_personas.md`](../quality_rubrics/_personas.md) | Produced concrete outside findings in 21 sessions | [#300] |
| [`_repo.md`](../quality_rubrics/_repo.md) | Its measures ran as written and settled the five measured themes without judgement | [#430] |

[#143]: https://github.com/paulf-999/ai-engineering-playbook/pull/143
[#149]: https://github.com/paulf-999/ai-engineering-playbook/pull/149
[#161]: https://github.com/paulf-999/ai-engineering-playbook/pull/161
[#168]: https://github.com/paulf-999/ai-engineering-playbook/pull/168
[#172]: https://github.com/paulf-999/ai-engineering-playbook/pull/172
[#246]: https://github.com/paulf-999/ai-engineering-playbook/pull/246
[#264]: https://github.com/paulf-999/ai-engineering-playbook/pull/264
[#300]: https://github.com/paulf-999/ai-engineering-playbook/pull/300
[#308]: https://github.com/paulf-999/ai-engineering-playbook/pull/308
[#430]: https://github.com/paulf-999/ai-engineering-playbook/pull/430
[#452]: https://github.com/paulf-999/ai-engineering-playbook/pull/452
[#474]: https://github.com/paulf-999/ai-engineering-playbook/pull/474
[#477]: https://github.com/paulf-999/ai-engineering-playbook/pull/477
[#480]: https://github.com/paulf-999/ai-engineering-playbook/pull/480
[#489]: https://github.com/paulf-999/ai-engineering-playbook/pull/489
[#915]: https://github.com/paulf-999/ai-engineering-playbook/pull/915
[#951]: https://github.com/paulf-999/ai-engineering-playbook/pull/951
