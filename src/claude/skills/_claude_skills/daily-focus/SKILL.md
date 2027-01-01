---
name: daily-focus
description: "Experimental: log ideas and time boxes in a private folder — run /daily-focus"
# slash-only, so its description costs no always-on context
disable-model-invocation: true
---

## 🤖 Instructions for Claude

- **First Line:** open `setup` with "🧪 Experimental until two weeks of use show it helps. Review due 2027-01-31."
- **Pre-check:** confirm `python3 --version` is 3.10 or newer, and if not tell the user and stop.
- **Read First:** read `references/_implementation.md` for each action's command, the folder and the errors.
- **Always:** run only the action typed, and for anything else list the four in the table there and stop.
- **Always:** pass the user's text on stdin through a quoted heredoc, as shown there, never as a command argument.
- **Always:** for `idea`, pick `quick` (a short sitting) or `deep` (needs time set aside) yourself, without asking.
- **Always:** reply to `idea` and `timebox` with only the line the script prints, so logging never interrupts the user's work.
- **Never:** start on a logged idea or task, or offer a reminder or alert.
- **Never:** copy an idea, task or to-do into a Git repo, commit, issue or pull request.

## 🎯 Purpose

Logs ideas and time spent on urgent work in one short command:

- **Ideas** — each gets a date and a size, so you can come back to it later.
- **Time Boxes** — closing one says how long it took, and how far over its budget it ran.
- **Private** — everything stays in one folder on your computer, outside any Git repo.

## 💡 Example Usage

```text
$ /daily-focus setup
🧪 Experimental until two weeks of use show it helps. Review due 2027-01-31.
Created /Users/you/.claude/_daily_focus/config.ini
Created /Users/you/.claude/_daily_focus/ideas.md
Created /Users/you/.claude/_daily_focus/timebox_log.md

$ /daily-focus idea a dashboard for slow builds
Logged a deep idea: a dashboard for slow builds

$ /daily-focus timebox 60 fix the failed data load
Started a 60-minute time box: fix the failed data load

$ /daily-focus timebox done
Closed after 85 min, 25 over its 60-minute budget: fix the failed data load
```

## ✨ Best For

Anyone who plans a day, then loses track of it to urgent work and new ideas.

**Caveats:** each computer keeps its own data, since nothing is synced.

- **No Alerts:** nothing interrupts you when a time box's budget runs out.

## 📚 References

- `scripts/daily_focus.py` — the script the skill runs
- `references/_implementation.md` — each action's command, the data folder, the settings and errors
- `evals.yaml` — 3 scenarios, each run by `make evals`
