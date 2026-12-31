# 🚀 Getting Started

**Purpose:** how to install this repo's Claude Code instructions, check they work, and undo them. They're mainly for teams using dbt, Airflow and Snowflake.

The steps come first, then reference sections:

| Section | What it covers |
|---|---|
| 📥 [Steps 1 to 6](#-1-clone-the-repo) | Install, try and undo it |
| 🔧 [What Installing Changes](#-what-installing-changes) | How Claude behaves afterwards |
| 💤 [What's Active](#-whats-active-and-what-waits) | When each part loads |
| 🧩 [What the Rules Assume](#-what-the-rules-assume) | The dbt and Airflow layout expected |
| 📖 [Words You'll Meet](#-words-youll-meet) | This repo's own terms |

## 👥 Is It for You?

- 🎯 **Who It's For:** people using the instructions, not maintaining this repo. The general standards suit any project.
- 📊 **Results and Cost:** in [measured runs](../other/rules_evidence/rules_measured.md), Claude followed the rules far more often with them installed. Its dbt work was more consistent but no more correct, at about twice the cost.
- 🧰 **Tools You Need:** Claude Code, git, make, Python 3 and `jq`, a small command-line tool.

## 📥 1. Clone the Repo

```bash
git clone https://github.com/paulf-999/ai-engineering-playbook.git
cd ai-engineering-playbook
```

Use a git clone, not a zip download, since the installer copies only the files git tracks.

## 🎯 2. Choose Where to Install

| Install | Command | Applies to | Use it when |
|---|---|---|---|
| 🏗️ **One repo** | `make install PROJECT=<path to repo>` | That repo only, through its `.claude/` folder | You want the team's rules in your team's repo, such as its dbt project |
| 🌍 **Everywhere** | `make install` | Every project you open in Claude Code | You want the same behaviour in all your work |

- 🤔 **Not Sure?** Start with one repo: it changes nothing else, and `make uninstall PROJECT=<path to repo>` undoes it.
- 🤝 **For a Team:** commit the repo's `.claude/` folder, so everyone gets the same rules. Check `git status` first, since the install also writes its own `settings.json` and record files there.

## ▶️ 3. Run It

First, decide on two optional parts:

- 🧪 **Test Check:** sends Claude back to run the repo's tests before it finishes. A one-repo install leaves it out, so add it with `make install PROJECT=<path to repo> HOOKS=1`. It needs a "Done means" line in the `CLAUDE.md` at the top of your repo, with your test commands in backticks, like [this repo's](../../CLAUDE.md). Use commands of two or more words, such as `make test`, since shorter ones are ignored.
- ⚙️ **Preferences:** the maintainer's own habits, listed in the [preferences table](../../src/claude/README.md#-preferences). A one-repo install never includes them, and an "Everywhere" install only does if you ask:
  - **Add or Remove Them:** run `make install PREFERENCES=1` or `make install PREFERENCES=0`, and later installs keep that choice.
  - **Saved Plans:** with these, each install also moves every saved plan into the folder for its status and month, and archives drafts and plan mode's own plans unchanged for 14 days.

Then run your command in your own terminal, since it asks you to type `install` and refuses to run inside Claude Code.

- 👀 **What It Shows First:** how many files it will install, any of yours it will replace, such as a `CLAUDE.md`, and any it will remove. It doesn't list a copy from an earlier install that you've since edited.
- 💾 **Backups:** nothing changes until you confirm, and any file it replaces is first backed up to `backups/` in your [Claude config directory](#-words-youll-meet).
- 🧰 **Without `jq`:** the install skips the blocked commands and automatic checks, and Claude can't submit a plan. Everyone using Claude in the repo needs it.

## 🧪 4. Try It

Open Claude Code in your dbt repo and ask:

> Add a dbt model that counts each customer's orders.

With the instructions installed, you should see Claude:

- 🏷️ name the model with its layer prefix, such as `mart_`, and put it in that layer's folder;
- 🧱 build it from CTEs, ending in a `final` CTE;
- 📝 write a YAML file describing the model and every column, with `unique` and `not_null` tests.

The [before-and-after example](../other/rules_evidence/dbt_before_and_after.md) shows one such run, next to the same request without the instructions.

## 🛠️ 5. If Nothing Changes

- 📂 **Check the Files Landed:** look for `.claude/rules/` and `.claude/.playbook_install_manifest` in the repo, or the same in `~/.claude` for an "Everywhere" install.
- 🔄 **Start a New Session:** Claude Code reads the instructions when a session starts.
- 📄 **Open a Matching File:** dbt rules load only once Claude works on a file under `models/`, so ask about a specific model.

## ↩️ 6. Undo It

Run `make uninstall` in your own terminal, with the same `PROJECT=` if you used one. It lists what it will remove, asks you to type `uninstall`, then removes it and restores the files it backed up.

## 🔧 What Installing Changes

Wherever you installed it, Claude works differently:

- 💬 **Replies:** Claude offers options before big changes. With the [preferences](../../src/claude/README.md#-preferences), it also uses British spelling and a scannable reply format.
- 🗺️ **Plans:** a plan of 15 or more lines must say what you want and how to check it's done, and work of 3 or more stages pauses after each one for your go-ahead. With the preferences, Claude saves your plans and notes outside your repos.
- 🔍 **Plan Review:** with the preferences, a separate Claude scores each plan of 30 or more lines, and checks you really made the decisions it lists as agreed.
  - **Sent Back:** up to twice, if decisions scores below 10/10, or intent, spec or plan below 8/10. Writing style is scored but never sends it back.
  - **Results:** you see them in the conversation if it's sent back, or in the approval dialog if not. A failed review lets the plan through.
- 🪝 **Automatic Checks:** hooks enforce parts of this, such as blocking long plans that skip those sections, as the [hooks README](../../src/claude/hooks/README.md) lists. A blocked list in the settings also stops Claude's file tools reading `.env` files. With the preferences, a check moves Claude into its own copy of a repo before it edits.
- 📬 **PR Reviews:** with the preferences, Claude reviews each PR it raises with `git-create-pr`, makes up to one round of fixes and posts the review without showing you first.

## 💤 What's Active, and What Waits

Most of what installs waits until your work needs it:

| Part | When it's active |
|---|---|
| 🔁 **Core instructions** | Every session, and a check in this repo keeps them under 4,000 tokens, per the [context cost report](../../maintenance/context_cost.md) |
| 📂 **Guides for a file type** | Only once Claude works on a matching file, so the Terraform guide never loads in a repo with no `.tf` files |
| 📚 **Detailed guides** | Only when a rule, skill or hook sends Claude to one |
| 🛠️ **Skills** | Only a one-line description loads until you ask for one, such as "create a PR" |
| 🪝 **Hooks and blocked commands** | In the background, and you notice them only when one stops Claude or reviews a plan |

## 🧩 What the Rules Assume

The dbt and Airflow rules follow one team's conventions. Claude uses them in a new or empty project, or where yours has no clear pattern:

| Area | The rules assume |
|---|---|
| 🏛️ **dbt layers** | Four layers under `models/`: `staging/`, `base/`, `mart/` and `publication/`. Staging models are incremental, and marts read from base models |
| 📁 **Other dbt folders** | `warehouse/` for dimensions, facts and the tables snapshots read, plus `intermediate/`, `operations/` and `dq_framework/` |
| 🏷️ **dbt model names** | Prefixes `staging_`, `mart_` and `pub_`, with none for base models |
| 🧩 **dbt macros and packages** | [Macros](../../src/claude/rules/on_demand/style_guides/dbt/_macros_and_keys_team_conventions.md) such as `create_surrogate_key()` and `limit_rows()`, and the packages listed there, all already in your project, since the install doesn't add them |
| 🔍 **dbt key and audit columns** | A surrogate key named `KEY`, and `DA_*` audit columns in staging models |
| 📸 **dbt snapshots** | Snapshots built in the Snowflake `WAREHOUSE` schema |
| 🌬️ **Airflow DAGs** | Each DAG is a folder under `dags/topics/<topic>/` with its own `config.yaml` |
| 📦 **Shared Airflow code** | It lives in `includes/`, and DAGs read their settings through its `your_dags_package.includes.common` module, which the install doesn't add |
| 🐳 **dbt runs in Airflow** | `DockerOperator`, with settings from that shared module |

Where your project already has its own clear layout, names, style or tools, Claude is told to follow those instead and say so once, so check what it writes. The general standards, such as testing and security, apply to any project.

## 📖 Words You'll Meet

| Term | Meaning |
|---|---|
| 📁 **Claude config directory** | The folder Claude Code reads its instructions and settings from, `~/.claude` unless `$CLAUDE_CONFIG_DIR` is set |
| 📏 **Rule** | A short markdown file telling Claude how to do one thing, such as name a dbt model |
| 📂 **`always_on`, `path_scoped`, `on_demand`** | The folders that decide when a rule loads: every session, only when Claude works on matching files, or only when another rule points Claude to it |
| 🔢 **Tokens** | Claude's unit of context, capped for always-on files by the [always-on budget](../target_architecture/design_principles/01_principles.md#-numbers-and-tests) |
| 🪝 **Hook** | A small script Claude Code runs by itself at set moments, such as when Claude says it has finished |
| 📝 **Executive summary, Intent and Spec** | The three sections a long plan opens with: the decisions agreed with you, then what you want and what will be built, per [`ai_sdlc_workflow.md`](../../src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md) |
| 🛑 **Phase gate** | A pause after each stage of multi-stage work, such as after each PR, so you can check it before Claude goes on |
