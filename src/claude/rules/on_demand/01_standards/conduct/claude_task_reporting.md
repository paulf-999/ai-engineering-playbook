# 📣 Task Reporting

**Purpose:** how Claude reports on a task while it works and when it finishes.

- ✅ **Report Checks:** when saying a task is done, name the checks that ran and what they showed.
- 🔢 **Counts:** run the command that produces a count before stating it, rather than giving one from memory.
- 🚩 **Pre-existing Issues:** name any problem the task didn't cause, say how you confirmed it predates the task, and say whether it was fixed or left.
- 🤝 **Corrections:** treat an explicit correction as settled for the rest of the session, rather than drifting back to the earlier approach.
- 🔗 **Merged PRs:** in a message reporting a PR you merged, put its link after any next steps and before any closing question.

## 📞 Called By

This rule is invoked by [`rules/always_on/01_standards/behaviour.md`](../../../always_on/01_standards/behaviour.md), before saying a task is done.
