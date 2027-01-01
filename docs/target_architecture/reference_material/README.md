# 📚 Reference Material

**Purpose:** the outside sources behind this repo's target architecture, for anyone checking or changing the design. Use it to see what each source is used for. You don't need it to use the Claude Code instructions.

## 🥇 Core

The design is built on these, each with a page here:

| Source | Used For |
|---|---|
| 🔄 [The AI-Native SDLC Playbook](https://academy.claude.com/courses/ai-native-sdlc-playbook) ([summary](core/anthropic_ai_native_sdlc.md)) | Anthropic's lifecycle and workflow guidance. Its [article](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) says plan files should note the record they came from |
| 📊 [DORA AI Capabilities Model Report](https://dora.dev/ai/capabilities-model/report/) ([summary](core/dora_ai_capabilities.md)) | The seven capabilities and how to build them |
| 🧑‍💼 [Handover Review](core/handover_review.md), sections 4 and 6 | The design's stance and priorities, from an outside review of the [old Claude configuration](../README.md#️-the-old-setup) |
| 🧩 [Agent Skills Specification](https://agentskills.io/specification) ([summary](core/agent_skills_spec.md)) | The required format and naming of a skill |

## 🥈 Supporting

These back specific limits and naming rules, so recheck the live page before relying on them:

| Source | Used For |
|---|---|
| 🧠 [How Claude Remembers Your Project](https://code.claude.com/docs/en/memory) | The always-on budget's 200-line basis, and that imports still load while path-scoped rules load only for matching files |
| 🛠️ [Extend Claude with Skills](https://code.claude.com/docs/en/skills) | Where Claude Code's skills go beyond the standard |
| 🤖 [Create Custom Subagents](https://code.claude.com/docs/en/sub-agents) | The agent template's fields, and listing `tools`, since omitting it grants every tool |
| 🧪 [Demystifying Evals for AI Agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Designing the rule, trigger and behaviour evals |
| 🔁 [How Warp Builds Self-Improving Agents on Claude](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude) | The feedback loop behind /claude-kaizen, and writing skills as principles with their reasons |

## 🏛️ AI Governance

These give the background to the [AI guardrails guide](../../guides/claude/ai_guardrails.md), and the design doesn't build on them:

| Source | Used For |
|---|---|
| ⚖️ [AI Governance Laws and Standards](further_reading/ai_governance.md) | The key points of the EU AI Act, GDPR, NIS2, DORA, ISO/IEC 42001 and NIST's AI framework |
| 💬 [Luís Rodrigues' LinkedIn post on AI governance](https://www.linkedin.com/posts/lfrodrigues_ai-governance-sounds-harder-than-it-is-you-share-7544741759092912129-d7X1/) | The prompt for that page |

## 🔖 To Revisit

The design doesn't build on this source yet. Come back to it at the time given:

| Source | Return When | Look For |
|---|---|---|
| 🏗️ [How Anthropic's Engineers Turn Ideas into AI Agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) (7 December 2026, read 2027-01-01) | The Claude model changes, or the evals are next reworked | Rerunning evals on each model upgrade, several trials per case, and test cases held back from tuning |

## 🧭 Weighing Them

- 🛠️ **Guidance and Standards:** the SDLC course, Claude Code docs, handover review and Agent Skills specification say what to do, but none shows a practice works.
- 🔬 **Evidence:** DORA's surveys show correlation rather than cause, so weigh them as signals.
- 📝 **Citing:** record the page or section, and the version or access date, for every claim taken.

## 🚫 Not Used

The design doesn't build on Claude Code's built-in [todo tracking](https://code.claude.com/docs/en/agent-sdk/todo-tracking), which follows Claude's own steps as it works. The user's tasks go in a separate list, per [`_todo_logging.md`](../../../src/claude/rules/on_demand/02_preferences/claude_working_files/_todo_logging.md).
