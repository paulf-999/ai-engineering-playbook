---
name: daily-focus
description: "Experimental: set up a private folder for logging ideas and time boxes — run /daily-focus setup"
# slash-only, so its description costs no always-on context
disable-model-invocation: true
---

## 🤖 Instructions for Claude

- **First Line:** open `setup` with "🧪 Experimental until two weeks of use show it helps. Review due 2027-01-31."
- **Pre-check:** confirm `python3 --version` is 3.10 or newer, and if not tell the user and stop.
- **Read First:** read `references/_implementation.md` for the folder, the settings and the errors.
- **Always:** run `python3 "${CLAUDE_SKILL_DIR}/scripts/daily_focus.py" setup` when the action is `setup`, and for anything else say `setup` is the only action and stop.
- **Always:** after `setup`, give the folder's path, and say its files are filled in by hand for now.
- **Never:** copy an idea, task or to-do into a Git repo, commit, issue or pull request.

## 🎯 Purpose

Sets up a private place to log ideas and time spent on urgent work:

- **One Folder** — settings, ideas and time boxes sit together, outside any Git repo.
- **Safe to Repeat** — running it again adds only what's missing, and never changes your files.

## 💡 Example Usage

```text
$ /daily-focus setup
🧪 Experimental until two weeks of use show it helps. Review due 2027-01-31.
Created /Users/you/.claude/_daily_focus/config.ini
Created /Users/you/.claude/_daily_focus/ideas.md
Created /Users/you/.claude/_daily_focus/timebox_log.md
Your files are in /Users/you/.claude/_daily_focus. Fill them in by hand for now.
```

## ✨ Best For

Anyone who plans a day, then loses track of it to urgent work and new ideas.

**Caveats:** each computer keeps its own data, since nothing is synced.

## 📚 References

- `scripts/daily_focus.py` — the script the skill runs
- `references/_implementation.md` — the data folder, its files, the settings and errors
- `evals.yaml` — 3 scenarios, each run by `make evals`
