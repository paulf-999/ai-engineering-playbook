# 🛠️ Maintenance Docs

> [!IMPORTANT]
> **For Repo Maintainers Only:** you don't need anything in this folder to install or use the Claude Code instructions.

**Purpose:** how this repo maintains itself.

- 💰 **[Context Cost](context_cost.md):** how much text each part of the config adds, and when it loads.
- 🛡️ **[Protected Files](protected_files.md):** what reviews and trims leave alone, and why.
- 🤝 **[Turned-Down Guardrail Changes](turned_down_guardrail_changes.md):** ideas not to suggest again without new evidence.
- 📊 **Quality:** how tests, rules and the repo are scored, in [`quality_rubrics.md`](quality/quality_rubrics.md), and their latest scores, in [`quality_audit.md`](quality/quality_audit.md). The latest verdict on each recurring review and test file is in [`governance_audit.md`](quality/governance_audit.md). Claude's hooks, rules, skills and agents are ranked by need on the pages linked from [`ai_guardrails.md`](../docs/guides/claude/ai_guardrails.md).
- ✍️ **Personal:** the maintainer's own writing rules, for [blog posts](personal/blog_posts.md) and [short text](personal/personal_voice.md), kept here for version control and never installed.
