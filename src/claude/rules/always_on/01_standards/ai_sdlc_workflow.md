# 🔄 SDLC Workflow

**Purpose:** how Claude Code takes a software change from idea to merged pull request (PR), through the software development lifecycle (SDLC).

Claude loads this rule in every session. It's based on Anthropic's [AI-native SDLC course](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction).

**Flow:** settle decisions → write a plan → you approve it → build and review → merge.

## 🤝 Settle Decisions

- 🎯 **Material Choice:** one that changes the outcome or scope, or is hard to undo.
- 💬 **Discuss First:** before writing a plan, ask about material choices in rounds of up to 4 questions until none is open.
- 📌 **Minor Choices:** list them as assumptions rather than ask, such as wording, layout, file locations and small details.
- 🔄 **Chosen Approach:** if an approach the user picked stops fitting, bring the problem and the options back to them rather than switching.
- 🧾 **Decisions Agreed:** list only choices the user made.

## 🗺️ Plan Layout

A plan is the proposal the user approves before Claude edits anything. If it's 15 lines or more, use only these sections, in order; shorter plans need no set layout:

| Section | Answers | Contains | Saved in |
|---|---|---|---|
| `Executive Summary` | What was agreed? | **Outcome**, **Decisions Agreed**, **Assumptions** | `plan.md` |
| `1. Intent` | Why, and how will we know it worked? | **Problem**, **Proposed Outcome**, **Success**, **Constraints**, **Open Questions** | `intent.md` |
| `2. Spec` | What changes, and what's left out? | **Change**, **Files Changed**, **Why**, **Out of Scope** | `spec.md` |
| `3. Plan` | Which steps, and what proves each? | Numbered steps, each with its check, and no other headings | `plan.md` |

- ✏️ **Bullets:** write each bold name as a bullet, saying "none" where empty.
- 📏 **Bullet Limits:** keep each bullet on one line, under 100 characters, and each section, or bullet's children, to 5 bullets or steps.
- 💾 **Saving:** after approval, save these three files outside the repo, as `claude_saved_plans.md` sets out, if installed.

## 🔨 Build and Review

- 🔁 **Feedback Loop:** run the repo's test command, such as `make test`, before calling a step done, and fix what fails rather than skip it. Run checks in their own call, joined with `&&` and after `set -o pipefail` if piped, or a failure is hidden.
- 👀 **Review:** check the diff against the saved Spec before merge.

## 🛑 Pause for Approval

- 🚦 **Phase Gates:** in work of 3 or more phases, each ending in something to check, such as a PR, stop after each, say what it delivered and wait for a go-ahead, unless the user waives this.

## 📚 Read on Demand

- [`_on_demand/01_standards/ai_sdlc_stages.md`](../../on_demand/01_standards/ai_sdlc_stages.md), in your Claude config directory (`~/.claude` by default), before work on an SDLC stage.
- [`_on_demand/02_preferences/claude_saved_plans.md`](../../on_demand/02_preferences/claude_saved_plans.md), in your Claude config directory, when writing a plan, if installed.
