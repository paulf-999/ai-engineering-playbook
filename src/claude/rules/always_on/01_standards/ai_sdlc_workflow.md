# 🔄 SDLC Workflow

**Purpose:** how Claude takes a code change from idea to merged pull request (PR), from Anthropic's [software development lifecycle (SDLC) course](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction).

| Stage | What happens |
|---|---|
| 1. Settle Decisions | Ask about key choices |
| 2. Plan Layout | Write plan; user approves |
| 3. Build and Review | Build, test, review, merge |
| 4. Pause for Approval | Long work pauses by phase |

## 🤝 Settle Decisions

- 🎯 **Material Choice:** one that changes the outcome or scope, or is hard to undo.
- 💬 **Discuss First:** before writing a plan, ask about material choices in rounds of up to 4 questions until none is open.
- 📌 **Minor Choices:** list them as assumptions rather than ask, such as wording, layout, file locations and small details.
- 🔄 **Chosen Approach:** if an approach the user picked stops fitting, bring the problem and the options back to them rather than switching.
- 🧾 **Decisions Agreed:** list only choices the user made.

## 🗺️ Plan Layout

A plan is the proposal the user approves before Claude edits anything. If it's 15 lines or more, use only these sections, in order; shorter plans need no layout:

| Section | Answers | Contains |
|---|---|---|
| `Executive Summary` | What was agreed? | **Outcome**, **Decisions Agreed**, **Assumptions** |
| `1. Intent` | Why, and how will we know it worked? | **Problem**, **Proposed Outcome**, **Success**, **Constraints**, **Open Questions** |
| `2. Spec` | What changes, and what's left out? | **Change**, **Files Changed**, **Why**, **Out of Scope** |
| `3. Plan` | Which steps, and what proves each? | Numbered steps, each with its check, and no other headings |

- ✏️ **Bullets:** write each bold name as a bullet, saying "none" where empty.
- 📏 **Bullet Limits:** keep each bullet on one line, under 100 characters, and each section, or bullet's children, to 5 bullets or steps.
- 💾 **Saving:** after approval, save `intent.md`, `spec.md` and `plan.md` (the rest) outside the repo, as `claude_saved_plans.md` sets out, if installed.

## 🔨 Build and Review

- 🔁 **Feedback Loop:** run the repo's test command, such as `make test`, before calling a step done, and fix what fails rather than skip it.
- 🔎 **Visible Failures:** run checks in their own call, joined with `&&` and after `set -o pipefail` if piped.
- 👀 **Review:** check the diff against the saved Spec before merge.

## 🛑 Pause for Approval

- 🚦 **Phase Gates:** in work of 3 or more phases, each ending in something to check, such as a PR, stop after each, say what it delivered and wait for a go-ahead, unless the user waives this.

## 📚 Read on Demand

- [`_rules_on_demand/01_standards/ai_sdlc_stages.md`](../../on_demand/01_standards/ai_sdlc_stages.md), in your Claude config directory (`~/.claude` by default), before work on an SDLC stage.
- [`_rules_on_demand/01_standards/claude_plan_github_issues.md`](../../on_demand/01_standards/claude_plan_github_issues.md), before asking for a plan's approval or building unattended, in a repo with `.github/ISSUE_TEMPLATE/claude_plan.md`.
- [`_rules_on_demand/02_preferences/claude_saved_plans.md`](../../on_demand/02_preferences/claude_saved_plans.md), when writing a plan, if installed.
