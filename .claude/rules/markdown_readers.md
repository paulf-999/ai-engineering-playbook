---
paths:
  - "**/*.md"
---
# 👤 Markdown Readers

**Purpose:** how to write this repo's markdown for readers who don't know the repo.

It covers pages people read, including rules that explain how the team works, such as [`ai_sdlc_workflow.md`](../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md). Skip skills, agents, templates and decision records, which have their own layouts. Where this differs from the [markdown style guide](../../src/claude/rules/on_demand/02_preferences/claude_markdown_style.md), follow this.

## ✍️ Writing

- 👤 **Reader:** write for a data professional, such as a data engineer or analyst, who knows Claude Code but has never opened this repo, came from a link in the middle of another task, and may leave within a minute.
- 🪜 **Layers:** open with a summary of 2 or 3 sentences that works alone, saying what the page is, who it's for and what they can do with it. On a page with 3 or more themes, follow it with a short overview table linking to each. Then give the main points, then the detail, with long tables and reference material at the end or on a child page.
- ✂️ **Relevance:** cut anything the reader doesn't need in order to act or decide, such as how the page was made or what an earlier draft got wrong.
- 🔗 **Show It:** explain a repo-specific term in plain words where it first appears, and link to a real example. Never define what that reader knows, such as "repo", "PR" or "Claude Code, an AI coding tool".
- 📊 **Tables over Bullets:** where 3 or more items share the same fields, such as a name, what it does and when to use it, use a table. Keep it to 3 columns and one short point per cell, and split a long one by theme. Keep bullets for items with nothing in common, and numbered lists for steps.

## 🔎 Checking

- 📏 **Length:** keep a rewritten page to no more words than the one it replaces, checking with `wc -w`, and cut or move detail to make room for anything you add.
- 🎯 **Same Facts:** in a rewrite, keep every instruction, and make no claim stronger or broader than the old page's, such as "stops" for a check that only catches some cases. Before finishing, compare each changed claim with the old page or the file it links to, and tell the user about any other page that describes a section you moved.
- 🧊 **Cold Read:** before showing the user a new or rewritten page, pipe it to one `claude -p --safe-mode --tools "" --max-turns 1` session, which sees none of this repo's setup. Ask what the page is for, judging by its opening alone, then what to cut or move down. Fix that once.
  - **Skip It For:** small edits.
