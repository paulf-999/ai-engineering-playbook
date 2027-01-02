# 🧠 Claude Config

**Purpose:** the source of a global Claude Code config, for anyone changing or installing it. `make install` copies it into your Claude config directory, so edit it here, not the installed copy.

## 📦 What's Here

| Path | What it holds |
|---|---|
| 🧭 [`CLAUDE.md`](CLAUDE.md) | Behavioural guidelines Claude reads every session |
| 📏 [`rules/`](rules/) | Short rule files, grouped by [when they load](#️-when-rules-load) |
| 🪝 [`hooks/`](hooks/) | Scripts Claude Code runs at set points, such as when Claude stops |
| 🛠️ [`skills/`](skills/) | Step-by-step workflows you run by name, such as `/git-create-pr` |
| 🤖 [`agents/`](agents/) | Subagents Claude delegates to for a separate context, such as a blind code review |
| 📋 [`_templates/`](_templates/README.md) | Starting points for new rules, skills, agents and scripts |

The rest of this page covers:

| To | See |
|---|---|
| 🧭 Tell rules apart | [Three Kinds of Rule](#-three-kinds-of-rule) |
| 🏗️ Share the config | [Installing into One Repo](#️-installing-into-one-repo) |
| 🛠️ Edit the config | [Changing It](#️-changing-it) |
| 👤 Choose optional extras | [Preferences](#-preferences) |
| 📖 Look up a term | [Words you'll meet](../../docs/guides/getting_started.md#-words-youll-meet) |

## ⏱️ When Rules Load

Every rule costs context, so its top folder, `always_on/`, `path_scoped/` or `on_demand/`, decides how often it loads, per the [rules README](rules/README.md).

- 📍 **Install Location:** `on_demand/` installs as `_rules_on_demand/`, outside `rules/`, since Claude Code loads files in `rules/` by itself.
- 🧩 **Child Files:** a name starting with `_` marks detail split from a parent rule, read only when the parent points to it.

## 🧭 Three Kinds of Rule

Each rule is a standard, a team convention or a preference, which decides whether it installs. The [rule kinds guide](../../docs/guides/claude/authoring_guide/_rule_classification.md) covers where each lives, when it installs and how to sort a rule.

- 📁 **Folders:** inside a load folder, `01_standards/` holds standards, `02_preferences/` holds preferences and `style_guides/` holds style guides.
- 🤝 **Team Conventions:** each sits beside the standard it extends, as `<name>_team_conventions.md`.

## 🏗️ Installing into One Repo

To share the config with a team, run `make install PROJECT=../my_dbt_repo` to install it into that repo's `.claude/` folder, then commit the folder. The [getting-started guide](../../docs/guides/getting_started.md#️-3-run-it) covers the hooks this leaves out, and where replaced files are backed up.

## 🛠️ Changing It

Change the config, including any `_team_conventions` file, by PR here, then reinstall, since `make install` overwrites the installed copy.

- 📐 **Shape:** the [authoring guide](../../docs/guides/claude/authoring_guide.md) covers writing a rule, skill or agent.
- ⚖️ **Need:** the [evaluation criteria](../../docs/target_architecture/design_principles/02_evaluation_criteria.md) decide if a component earns its context cost.
- ✅ **Checks:** `make test` checks rule structure, and pre-commit keeps always-on context within budget.

Skills are grouped in [`_atlassian_skills/`](skills/_atlassian_skills/README.md), [`_claude_skills/`](skills/_claude_skills/README.md) and [`_git_skills/`](skills/_git_skills/README.md), but install directly under `skills/`.

## 👤 Preferences

These are optional, and the [getting-started guide](../../docs/guides/getting_started.md#️-3-run-it) says which installs include them.

| Preference | What it does |
|---|---|
| 📤 **Reply format** | Gives each reply its own context, ends with a clear question when a decision is needed, and gives longer replies a bold Summary, short themed bullets and numbered next steps |
| 🔑 **Bold-keyword bullets** | Starts each rule or definition bullet with its key term in bold, in replies, docs, tickets and commits |
| 🗂️ **Saved plans** | Saves each approved plan, with its intent and spec, to your config's `_plans/`, in a folder for its status, year and month |
| 📝 **TODO list** | Adds "add to my TODOs" items to a table in your config's `_skill_data/claude_daily_focus/TODO.md`, and moves finished ones to its completed table |
| ✏️ **Writing style** | Keeps prose brief, with one idea per sentence, says what something does before how it works, and uses British spelling |
| 🧱 **Markdown style** | Gives headings, bullets and table rows an emoji, caps lists at 5 items, and opens each list with a lead-in |
| 🔍 **PR review** | Reviews each new PR it raises, with up to one round of fixes, and posts the review without showing you first. It merges only with your go-ahead, and asks you again if any scored theme is below 8 out of 10 |
| 🗺️ **Plan review** | Has a separate Claude [score longer plans](hooks/README.md#-plan-review), and sends a weak one back before you see it |
| 🌳 **Worktree edits** | Blocks a session's first edit in a repo's main folder once, so Claude moves into its own copy when another session may share it |
| 🧰 **Working habits** | Shares a first version early, offers slimming beside removal, and deletes merged branches without asking |
| 🙈 **Blind reviews, loops and batches** | Sets how to get an unprimed review, and how to run work unattended |
| 🔁 **Setup-tuning skills** | Adds `/claude-kaizen` and `/claude-capture-session-prompts`, for improving your own setup |
| 🎯 **Daily focus** | Adds `/claude-daily-focus`, for logging ideas and timing urgent work in a private folder, and a 3 or 4 line brief to start your day |
| 📄 **Drafts, errors and session notes** | Saves drafts to your config's `_drafts/`, error write-ups to `_drafts/errors/`, and long-task notes to `_sessions/` |

- 💰 **Cost:** the reply, writing style (including bold-keyword bullets), PR review, working-files and working-habits rules load in every session. Their detail, saved plans and Markdown style load on demand, and the plan review and worktree checks run as [hooks](hooks/README.md). The [context cost report](../../maintenance/context_cost.md) gives each one's tokens.
- ⚠️ **Limits:** without them Claude stops reading an existing `TODO.md`, plans or drafts, offers options unnumbered, no longer keeps to British spelling, no longer reviews each plan or new PR by itself, and asks before deleting a merged branch.
