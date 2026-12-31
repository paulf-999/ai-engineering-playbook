# 🏗️ Target Architecture

**Purpose:** how this repo's Claude Code setup is designed, for anyone changing it or deciding whether to use it. Use it to see what Claude reads when, how cost and benefit are measured, and which page covers each part. The [build progress issue](https://github.com/paulf-999/ai-engineering-playbook/issues/235) lists what's left to build.

## 📋 Executive Summary

A small core is read in every session, everything else only when a task needs it, and a regular review removes any part that isn't helping.

- 🌱 **Small Core:** only the [required group](architecture/_tiers.md) loads in every session or runs on every PR.
- 📥 **On Demand:** everything else loads only when a task calls for it.
- 💰 **Budget:** an automatic check caps how much text loads into every session.
- 📏 **Measures:** each regular review records what it acts on, per the [measures](architecture/_measures.md).

## 🗂️ The Design in Detail

| Page | What It Covers |
|---|---|
| 🧭 [Design principles](design_principles.md) | **Read this next:** the principles every part follows |
| ✅ [Evaluation criteria](design_principles/02_evaluation_criteria.md) | The checks to pass when adding a rule, skill, hook or agent |
| 🧩 [Implementation overview](implementation_overview.md) | How each claim in the README intro is built, with links to the files |
| 🎚️ [Tiers](architecture/_tiers.md) | The three groups every component sits in, by when it loads, and tool access |
| 🔄 [Workflow](architecture/_workflow.md) | The steps from plan to PR, including commits, and the order practices are adopted in |
| 💰 [Budget and guards](architecture/_budget_and_guards.md) | What the always-on budget counts and caps, and what protects the design and `main` |
| 📏 [Measures](architecture/_measures.md) | What each regular review records from session transcripts and git history, and how it acts |
| 📚 [Reference material](reference_material/README.md) | The design's sources, which each choice follows through the [principles'](design_principles/01_principles.md) Source column |

## 🏛️ The Old Setup

This design replaces [`claude_ai_playbook`](https://github.com/paulf-999/claude_ai_playbook), a personal Claude Code setup reviewed at commit `915685f` (2026-10-31). Its safe installer, tests and checks made it reproducible, but it had the problems below.

### 🚩 Where Complexity Outran Evidence

- 🏋️ **Always-On Weight:** about 30,000 tokens of rules loaded every session, whatever the task, and nothing measured how many a task used.
- 🔁 **Per-Turn Overhead:** a hook added the response-format rules to every prompt, including trivial ones.
- 📐 **Rules about Rules:** standards for writing, scoring and dating rules added upkeep without changing engineering results.
- 🗣️ **Advisory Controls:** most safeguards were written rules that relied on Claude checking itself.
- 📉 **No Outcome Data:** nothing recorded delivery time, rework or human effort, so nobody could tell which components helped.

The lessons carried forward: start minimal, review each old component for those patterns before porting it, and keep the old setup's safe installer, portable paths, checks that can fail, on-demand loading and fresh-context review.

## 📖 Further Reading

The design doesn't cite these yet, but each gives a view the others don't:

- 📈 **[State of AI-Assisted Software Development 2025](https://dora.dev/research/2025/dora-report/):** survey evidence on AI adoption and outcomes.
- ⚖️ **[METR's Trial of early-2025 AI on Experienced Developers](https://arxiv.org/abs/2507.09089):** a randomised trial showing felt speed-ups can hide real slowdowns.
- 🧰 **[Harness Engineering for Coding Agent Users](https://martinfowler.com/articles/harness-engineering.html):** when to guide Claude and when to enforce, from outside Anthropic.
- 📘 **[Best Practices for Claude Code](https://code.claude.com/docs/en/best-practices):** Anthropic's split between guidance Claude may follow and rules that always hold.
- 🏛️ **[The TOGAF Standard, 10th Edition](https://www.opengroup.org/togaf)** ([summary](reference_material/further_reading/togaf_standards.md)): a shared method and vocabulary for enterprise architecture.
