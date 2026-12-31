# 🧠 Claude Config

**Purpose:** the source of a global Claude Code config, which `make install` copies into your Claude config directory, so edit it here rather than in the installed copy.

## 📦 What's Here

| Path | What it holds |
|---|---|
| 🧭 [`CLAUDE.md`](CLAUDE.md) | Behavioural guidelines Claude reads every session |
| 📏 [`rules/`](rules/) | Short rule files, grouped by when they load |
| 🪝 [`hooks/`](hooks/) | Scripts Claude Code runs at set points, such as before a tool call or when Claude stops |
| 🛠️ [`skills/`](skills/) | Step-by-step workflows you run by name, such as `/git-create-pr`, grouped in [`_atlassian_skills/`](skills/_atlassian_skills/README.md), [`_claude_skills/`](skills/_claude_skills/README.md) and [`_git_skills/`](skills/_git_skills/README.md), which install flat |
| 🤖 [`agents/`](agents/) | Subagents Claude delegates to for a separate context, such as a blind code review |
| 📋 [`_templates/`](_templates/README.md) | Starting points for new rules, skills, agents and scripts |

## ⏱️ When Rules Load

Every rule costs context, so its top folder, `always_on/`, `path_scoped/` or `on_demand/`, decides how often it loads, per the [rules README](rules/README.md). A kind folder inside it, `01_standards/` or `02_preferences/`, says what [kind of rule](#-three-kinds-of-rule) it is. A team convention sits beside the standard it extends as `<name>_team_conventions.md`, and style guides sit in `style_guides/`.

<details>
<summary>Where on-demand and child files go</summary>

- 📍 **Install Location:** `on_demand/` installs as `_on_demand/`, outside `rules/`, since Claude Code loads files in `rules/` by itself.
- 🧩 **Child Files:** a name starting with `_` marks detail split from a parent rule, read only when the parent points to it.

</details>

## 📖 Terms

The few words this config uses that you might not know are in the getting-started guide's [words you'll meet](../../docs/guides/getting_started.md#-words-youll-meet).

## 🧭 Three Kinds of Rule

Each rule is a standard, a team convention or a preference, which decides whether it installs.

- 🧭 **Sorting:** the [rule kinds guide](../../docs/guides/claude/authoring_guide/_rule_classification.md) sets out each kind, where it lives, when it installs and how a rule is sorted.

## 👤 Preferences

<details>
<summary>Show the preferences, their cost and limits</summary>

| Preference | What it does |
|---|---|
| 📤 **Reply format** | Gives each reply its own context, ends with a clear question when a decision is needed, and gives longer replies a bold Summary, short themed bullets and numbered next steps |
| 🔑 **Bold-keyword bullets** | Starts each rule or definition bullet with its key term in bold, in replies, docs, tickets and commits |
| 🗂️ **Saved plans** | Saves each approved plan, with its intent and spec, to your config's `_plans/`, in a folder for its status, year and month |
| 📝 **TODO list** | Adds "add to my TODOs" items to a table in your config's `TODO.md`, and moves finished ones to its completed table |
| ✏️ **Writing style** | Keeps prose brief, with one idea per sentence, says what something does before how it works, and uses British spelling |
| 🧱 **Markdown style** | Gives headings, bullets and table rows an emoji, caps lists at 5 items, and opens each list with a lead-in |
| 🔍 **PR review** | Reviews each new PR it raises, with up to one round of fixes, and posts the review without showing you first. It merges only with your go-ahead, and asks you again if any scored theme is below 8 out of 10 |
| 🗺️ **Plan review** | Has a separate Claude score each plan of 30 or more lines, and sends a weak one back before you see it |
| 🌳 **Worktree edits** | Blocks a session's first edit in a repo's main folder once, so Claude moves into its own copy when another session may share it |
| 🧰 **Working habits** | Shares a first version early, offers slimming beside removal, and deletes merged branches without asking |
| 🙈 **Blind reviews, loops and batches** | Sets how to get an unprimed review, and how to run work unattended |
| 🔁 **Setup-tuning skills** | Adds `/claude-kaizen` and `/claude-capture-session-prompts`, for improving your own setup |
| 📄 **Drafts, errors and session notes** | Saves drafts to your config's `_drafts/`, error write-ups to `_errors/`, and long-task notes to `_sessions/` |

- 📥 **Install:** the [getting-started guide](../../docs/guides/getting_started.md#️-3-run-it) says which installs include them.
- 💰 **Cost:** the reply, writing style (including bold-keyword bullets), PR review, working-files and working-habits rules load in every session. Their detail, saved plans and Markdown style load on demand, and the plan review and worktree checks run as [hooks](hooks/README.md). The [context cost report](../../maintenance/context_cost.md) gives each one's tokens.
- ⚠️ **Limits:** without them Claude stops reading an existing `TODO.md`, plans or drafts, offers options unnumbered, no longer keeps to British spelling, no longer reviews each plan or new PR by itself, and asks before deleting a merged branch.

</details>

## 🏗️ Installing into One Repo

To share the config with a team, run `make install PROJECT=../my_dbt_repo` to install it into that repo's `.claude/` folder, then commit the folder.

- 📥 **Options:** the [getting-started guide](../../docs/guides/getting_started.md#️-3-run-it) covers the hooks a one-repo install leaves out, and where replaced files are backed up.

## 🛠️ Changing It

Change the config by PR here, then reinstall.

<details>
<summary>Conventions, shape, need and checks</summary>

- 🤝 **Team Conventions:** change a `_team_conventions` file by PR here, then reinstall, since `make install` overwrites the installed copy.
- 📐 **Shape:** the [authoring guide](../../docs/guides/claude/authoring_guide.md) covers writing a rule, skill or agent.
- ⚖️ **Need:** the [evaluation criteria](../../docs/target_architecture/design_principles/02_evaluation_criteria.md) decide if a component earns its context cost.
- ✅ **Checks:** `make test` checks rule structure, and pre-commit keeps always-on context within budget.

</details>
