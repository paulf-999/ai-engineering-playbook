# 🧰 Skills and Agents

**Purpose:** the ratings for the limits built into this repo's skills and agents, as part of [All Guardrails](../_all_guardrails.md). The [key](../_all_guardrails.md#-key) explains each column.

The tables group guardrails by the problem they prevent.

## 🤖 Limits on Agents

These keep an agent, or an unattended run, to the job it was given.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 👓 [Read-only code reviewer](../../../../../src/claude/agents/core/code-reviewer/AGENT.md) | A reviewer editing the code it judges | Its tool list has no edit or shell tool | Enforced | 9 | Should | ✅ Keep |
| 2 | ✍️ [Technical writer with no shell](../../../../../src/claude/agents/core/technical-writer/AGENT.md) | A drafting agent publishing its own text | Its tool list has no shell tool | Enforced | 8 | Could | ✅ Keep |
| 3 | 🌙 [Nightly kaizen limits](../../../../../src/sh/claude_run_kaizen_nightly.sh) | An unattended run editing other files, leaking a secret or merging | In live tests, refused edits outside the rules and reads outside its folders | Enforced | 8 | Must | ✅ Keep |

## 📤 Safe Publishing

These aim to stop code, reviews, pages and tickets going out wrongly or before you approve them.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔀 [Create-PR limits](../../../../../src/claude/skills/_git_skills/git-create-pr/SKILL.md) | Commits to `main`, force-pushes and staged secret files | Not tracked | Advisory | 5 | Should | ✅ Keep |
| 2 | 🙋 [Review approval](../../../../../src/claude/skills/_git_skills/git-review-pr/SKILL.md) | Posting unseen reviews, or obeying text in a PR | Not tracked | Advisory | 6 | Must | ✅ Keep |
| 3 | 📬 [Confluence](../../../../../src/claude/skills/_atlassian_skills/confluence-create-page/SKILL.md) and [Jira](../../../../../src/claude/skills/_atlassian_skills/jira-create-issue/SKILL.md) approval | Pages or tickets created before you see them | Not tracked | Advisory | 5 | Should | 📉 Not Doing Enough |

## 🔐 Keeping Secrets Out

These guard against a secret ending up in a PR comment or a report.

| # | Guardrail | What it stops | Evidence it fired | Strength | Score | MoSCoW | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | 🔒 [Review secret check](../../../../../src/claude/skills/_git_skills/git-review-pr/scripts/git_review_pr_post.sh) | Posting a secret in a PR comment | On 2026-12-29, posted 8 reviews and refused 1, a false alarm over sample text | Enforced | 6 | Should | ✅ Keep |
| 2 | 🙈 [Prompt log masking](../../../../../src/claude/skills/_claude_skills/claude-capture-session-prompts/scripts/capture_session_prompts.py) | Secrets written to a prompt report | Not tracked. In tests, masked common key formats, password-like values, including after a flag such as `--password`, passwords in connection URLs and `curl -u` logins, and bearer tokens. It changed none of 6,760 real prompts by mistake | Enforced | 5 | Should | ✅ Keep |
