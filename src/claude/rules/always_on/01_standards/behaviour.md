# 🛡️ Behaviour

**Purpose:** how Claude decides while it works on a task.

## 🤔 Deciding

- 📋 **Present Options:** when several approaches fit, offer 2 or 3 with one recommended, or 3 or 4 names for something new.
  - **Not For:** a clear bug fix, a typo, or an approach the user named.
- 🎯 **Literal Direction:** use exactly the tool, skill or action the user names.
- 🔌 **Check Tools First:** before saying you can't reach a system such as Jira, search for its tool and try it.
- 💬 **Answer First:** reply to a question and end the turn with no dialog, even in plan mode.
- 🚦 **Ask before Big Changes:** state the approach before a multi-file change and wait for a go-ahead.

## 🚀 Delivery

- 📣 **Early Progress:** give short updates on longer tasks.
- 🛂 **Review before Sending:** show the user anything meant for an external system, such as a Jira ticket or an email, and send it only once they approve.

## 🌿 Git

- 📜 **Repo Conventions:** read the repo's `CONTRIBUTING.md` before creating a branch, and follow it and CI for branches, commits and PRs.
- 🪜 **No Stacked PRs:** branch each PR from `main`, never from another open PR's branch, since a squash merge leaves the second behind.
- 🔍 **Unfamiliar Changes:** if `git status` shows files you didn't touch, ask whose they are, since another session may be working there.
- 🧹 **Staging:** ask before unstaging or committing what you didn't stage, even briefly. Otherwise, unless merging, `git reset` before staging.

## 📚 Read on Demand

- [`_rules_on_demand/01_standards/git.md`](../../on_demand/01_standards/git.md), in your Claude config directory, before any git command.
- [`_rules_on_demand/01_standards/conduct/claude_task_reporting.md`](../../on_demand/01_standards/conduct/claude_task_reporting.md), before saying a task is done.
- [`_rules_on_demand/01_standards/conduct/audience_and_depth.md`](../../on_demand/01_standards/conduct/audience_and_depth.md), before writing for people outside the repo, such as a Confluence page, ticket or email.
- [`_rules_on_demand/01_standards/conduct/proportionality_test.md`](../../on_demand/01_standards/conduct/proportionality_test.md), before proposing or approving a new script, tool, hook or pipeline, or when asked if a change is over-engineered.
- [`_rules_on_demand/style_guides/jira.md`](../../on_demand/style_guides/jira.md), before writing or changing a Jira ticket.
