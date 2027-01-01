# 🤖 AI-Operable Data Platform

**Purpose:** general guidance for data platform engineers who want their platform to be AI-operable. **AI-operable** means AI agents can run and change the platform, with a person approving what they do, not just write code for it. Use this page to see what's stopping an agent, and build a backlog from it.

| Section | What It Gives You |
|---|---|
| 🎯 [The Test](#-the-test) | One question to ask of each type of change |
| 🚧 [Three Blockers](#-three-blockers-to-clear) | What slows people and agents down: knowledge, process and access |
| 🧰 [Four Needs](#-four-things-an-agent-needs) | What an agent needs: meaning, safe places to fail, a way in and feedback |
| ⚠️ [Keep It Safe](#️-keep-it-safe) | How to limit what an agent can do, and the harm it could cause |
| 👣 [First Steps](#-first-steps) | How to try it on one change |

For making the data itself ready for AI, see the [AI-ready data platform](ai_ready_data_platform.md).

## 🎯 The Test

> Could an agent make this change end to end, with a human only approving it?

Ask it of one type of change at a time, such as adding a column to a table. Each "no" points to a blocker to clear or something the agent lacks. A "yes" means the process is ready, not that every agent should have access.

## 🚧 Three Blockers to Clear

These slow people down too, so clearing them helps the whole team.

| Blocker | What It Looks Like | What to Do |
|---|---|---|
| 🧠 Knowledge | The steps live in a few people's heads | Write them down as runbooks in Git, even rough ones |
| 🖱️ Process | Changes are made by hand or through tickets | Define them as code, so each change is a pull request |
| 🔑 Access | One person holds the access, and others must request it tool by tool | Offer people and agents scoped roles that cover every tool a task needs, starting in non-production |

Access is easy to overlook: a shared runbook or Claude skill is no use to someone who can't reach the tools it relies on.

## 🧰 Four Things an Agent Needs

| Need | What to Provide | Without It |
|---|---|---|
| 📖 Meaning | Definitions it can read, such as dbt docs, a semantic layer and data contracts | It guesses what the data means |
| 🧪 Safe Places to Fail | Throwaway environments, such as Snowflake zero-copy clones | It can only test on something that matters |
| 🔌 A Way In | Tools it can call, such as APIs or a Model Context Protocol (MCP) server | It has to click through screens, or ask a person to |
| 🔁 Feedback | Logs, test results and job status it can read | Only a person can tell whether the change worked |

## ⚠️ Keep It Safe

Start with the [Governed Agents](ai_ready_data_platform.md#-governed-agents) advice on identity, access and hard-to-undo actions, then add these:

- 🔒 **Read-Only First:** this applies to production, so an agent can make changes in non-production from the start.
- 🪪 **Widen Slowly:** use each agent's audit trail to decide when to give it more access.
- 👀 **Real Approval:** keep changes small enough for the approver to understand.
- 🎭 **Cloned Data:** mask personal data in clones, since they hold the same data as the original.

## 👣 First Steps

1. **Pick One Change:** choose a frequent, low-risk one that can be undone.
2. **Apply the Test:** list every point where a person has to step in, other than to approve.
3. **Sort the List:** match each point to a blocker or need on this page, and use the result as your backlog.
4. **Try It with an Agent:** run the change in non-production, and add whatever stops it to the backlog.
