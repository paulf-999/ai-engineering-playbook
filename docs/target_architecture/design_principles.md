# 🧭 Design Principles

**Purpose:** the principles every part of this repo's Claude Code instructions follows, for anyone adding or reviewing a component: a rule, skill, hook or agent. Read the summary, then these pages in order.

| Page | Use It To |
|---|---|
| 📜 [The principles](design_principles/01_principles.md) | See each principle, and how it's checked |
| ✅ [Evaluation criteria](design_principles/02_evaluation_criteria.md) | See what a new or ported component must pass |

## 📋 Executive Summary

- 🌱 **Stance:** a small required core, with skills and agents used only when a task needs them, as the [handover review](reference_material/core/handover_review.md) recommends.
- ⚖️ **Bar:** the instructions must do better than a minimal setup of just `CLAUDE.md`, tests and automatic checks, on results, effort or consistency.
- ➕ **Adding:** a component from the [old setup](README.md#️-the-old-setup) is reviewed one file at a time for the bloat that made that setup costly, then brought over, slimmed or left out.
- 🗑️ **Keeping:** each [regular review](design_principles/01_principles.md#-numbers-and-tests) decides whether a component stays, per the principles.
- ⚠️ **Watch For:** processes that make agents run every time, too much text loaded into every session, and rules that repeat automatic checks.

The design is adopted, and the [build progress issue](https://github.com/paulf-999/ai-engineering-playbook/issues/235) tracks what's outstanding.

## 📖 Terms

The two pages also use these terms:

- 📥 **Always-On:** text that loads into every session, meaning every conversation with Claude Code, whatever the task.
- 📜 **Session Transcripts:** the record Claude Code keeps of each session, in the Claude config directory's `projects/` folder, which each regular review reads for evidence of use.
