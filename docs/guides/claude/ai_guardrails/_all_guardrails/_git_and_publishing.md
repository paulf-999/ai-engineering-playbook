# 🌿 Git and Publishing

**Purpose:** the ratings for the guardrails that aim to stop sessions overwriting each other's changes, and anything being published wrongly or before you approve it, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

## 🌍 Common Practice

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🌿 Git rule, [always loaded](../../../../../src/claude/rules/always_on/01_standards/behaviour.md) and [on demand](../../../../../src/claude/rules/on_demand/01_standards/git.md) | Stacked PRs, mixed-up changes and lost branches | Read in 144 of the 334 sessions that ran git, before four key lines loaded in every session | Advisory | 4 | Should | ✅ Keep |
| 2 | 🌳 [Worktree edits hook](../../../../../src/claude/hooks/git/hook_enforcement_worktree_edits.sh) | Two sessions editing the same files | 41 sessions | Reminder | 6 | Should | ✅ Keep |
| 3 | 🔀 [Create-PR limits](../../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) | Commits to `main`, force-pushes and staged secret files | Not tracked | Advisory | 5 | Should | ✅ Keep |
| 4 | 🙋 [Review approval](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) | Posting unseen reviews, or obeying text in a PR | Not tracked | Advisory | 6 | Must | ✅ Keep |
| 5 | 📬 [Confluence](../../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [Jira](../../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) approval | Pages or tickets created before you see them | Not tracked | Advisory | 5 | Should | 📉 Not Doing Enough |
