# 🛠️ claude-daily-focus Implementation

**Purpose:** the command for each action, how to write the brief, where the skill keeps its files, what each setting does and how to handle errors.

## 🔄 Actions

Run each as `python3 "${CLAUDE_SKILL_DIR}/scripts/daily_focus.py" <arguments>`:

| The user types | Arguments | Text on stdin |
|---|---|---|
| 🛠️ `setup` | `setup` | None |
| 💡 `idea <text>` | `idea quick` or `idea deep` | The idea |
| ⏱️ `timebox <minutes> <task>` | `timebox <minutes>` | The task |
| ✅ `timebox done` | `timebox done` | None |
| 📰 `brief` | `brief` | None |

Pass the text word for word through a heredoc with a quoted marker, so the shell runs nothing in it:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/daily_focus.py" idea quick <<'DAILY_FOCUS_TEXT'
<the user's text>
DAILY_FOCUS_TEXT
```

- **Marker in the Text:** if a line of the text is exactly `DAILY_FOCUS_TEXT`, use a different marker, since that line would end the heredoc and the shell would run the rest.
- **Minutes:** pass only a whole number, working it out from a time such as `1h`, and ask if it's missing.
- **After `setup`:** give the folder's path, and ask the user to fill in `repo_folders` and `git_authors` in `config.ini`, which the brief needs to find their commits.
- **Several Open:** `timebox done` closes the latest one.

## 📰 Brief

The script prints the facts, and Claude turns them into 3 lines, or 4 when **Extra line** isn't `none`:

```text
Last on:    <the most recent work, from the last active day's commits and time boxes, grouped by topic>
Slipped:    <Top 3 items with no matching commit or time box, and what displaced them>
Start with: <one Top 3 item, or a pending to-do if there's no Top 3, and why>
<Label>:    <the extra line, only when there is one>
```

- **Only These Lines:** add no greeting, heading, question or offer, and keep each to one sentence.
- **Extra Line:** label it `Overran`, `Stuck` or `Idea`, to match what it's about, and never add one the script didn't give.
- **Nothing There:** still write the line, such as `Slipped:    nothing, as your Top 3 is empty`.
- **Couldn't Read:** name the file or folder in brackets at the end of the line it affects, never on a line of its own.
- **Not Closed:** say so for an open time box, and never guess how long it took.
- **Progress:** match by meaning, since a commit rarely quotes its to-do, and say "no sign of progress" rather than that none was made.

## 📁 Data Folder

The folder is `DAILY_FOCUS_DIR`, or `_skill_data/claude_daily_focus/` in the Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset). The script refuses one inside a Git repo, so private notes can't be committed.

| File | What it holds |
|---|---|
| ⚙️ `config.ini` | The settings below |
| 💡 `ideas.md` | A row per idea, with its date and size |
| ⏱️ `timebox_log.md` | A row per time box, with its start, budget in minutes, end and task, in UTC, and a blank end while it's open |
| 📝 `TODO.md` | The to-do list, which the TODO logging rule adds to and the brief only reads. It stays in the default folder if `DAILY_FOCUS_DIR` is set |

## ⚙️ Settings

The brief reads these, and uses the default for any that `config.ini` lacks.

| Setting | Default | What it sets |
|---|---|---|
| 📝 `todo_file` | `_skill_data/claude_daily_focus/TODO.md` in the Claude config directory | The to-do list to read |
| 🌿 `repo_folders` | Empty | The folders that hold the user's Git repos, up to 3 levels down, one per indented line |
| 👤 `git_authors` | Empty | Other names or emails on the user's commits, one per indented line, such as the GitHub username on merges, added to each repo's own `user.name` and `user.email` |
| 📅 `idea_day` | `Monday` | The day to raise an old idea |
| ⏰ `overrun_percent` | 50 | How far over its budget a time box runs before it's mentioned |
| 🔝 `top_3_days` | 10 | How many days an item stays in the Top 3 before it's questioned |
| 🕰️ `old_idea_days` | 30 | How many days old an idea is before it's raised |

## 🧯 Errors

| Symptom | Cause | Fix |
|---|---|---|
| `is inside the Git repo` | The data folder, or one above it, is a repo | Ask the user for a folder outside any repo, and have them set `DAILY_FOCUS_DIR` to it in their shell profile |
| `is a relative path`, or `is a file` | `DAILY_FOCUS_DIR` isn't the full path of a folder | Have them set it to one |
| `doesn't exist` | Setup hasn't run, or a file was deleted | Offer to run `setup`, which adds only what's missing |
| `No time box is open` | Every one is closed, or its row was edited into another format | Tell the user, and change nothing |
| `has a setting that can't be read` | A value in `config.ini` is the wrong kind, such as `Mon` for a day | Tell the user which one the message names |
| The brief misses the user's commits | They're under another name, or over 30 days old | Have them add the name to `git_authors` |
| Permission denied | The data folder isn't writable | Have them set `DAILY_FOCUS_DIR` to one that is |
