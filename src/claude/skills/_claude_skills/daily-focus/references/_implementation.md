# 🛠️ daily-focus Implementation

**Purpose:** where the skill keeps its files, what each setting does and how to handle errors.

## 📁 Data Folder

The folder is `DAILY_FOCUS_DIR`, or `_daily_focus/` in the Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset). The script refuses one inside a Git repo, so private notes can't be committed.

| File | What it holds |
|---|---|
| ⚙️ `config.ini` | The settings below |
| 💡 `ideas.md` | A row per idea, with its date and size |
| ⏱️ `timebox_log.md` | A row per time box, with its start, budget in minutes, end and task |

## ⚙️ Settings

Nothing reads these yet. They're for a daily brief, which a later version adds.

| Setting | Default | What it sets |
|---|---|---|
| 📝 `todo_file` | `TODO.md` in the Claude config directory | The to-do list to read |
| 🌿 `repo_folders` | Empty | The folders that hold the user's Git repos, one per indented line |
| 📅 `idea_day` | `Monday` | The day to raise an old idea |
| ⏰ `overrun_percent` | 50 | How far over its budget a time box runs before it's mentioned |
| 🔝 `top_3_days` | 10 | How many days an item stays in the Top 3 before it's questioned |
| 🕰️ `old_idea_days` | 30 | How many days old an idea is before it's raised |

## 🧯 Errors

| Symptom | Cause | Fix |
|---|---|---|
| `is inside the Git repo` | The data folder, or one above it, is a repo | Ask the user for a folder outside any repo, and have them set `DAILY_FOCUS_DIR` to it in their shell profile |
| `is a relative path`, or `is a file` | `DAILY_FOCUS_DIR` isn't the full path of a folder | Have them set it to one |
| Permission denied | The data folder isn't writable | Have them set `DAILY_FOCUS_DIR` to one that is |
