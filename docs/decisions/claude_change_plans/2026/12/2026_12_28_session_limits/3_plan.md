# Plan: Limit Test Load and Warn about Long Claude Turns

> 🗺️ **plan.md:** This file lists HOW a change will be made, step by step, and what proves each step worked.

**Plan Status:** 🟢 Active\
**Updated:** 2026-12-28\
**Branch:** feature/long_turn_notification

See [1_intent.md](1_intent.md) and [2_spec.md](2_spec.md).

## Executive Summary

- **Outcome:** tests leave CPU for other sessions, and a pop-up flags any long-running Claude turn.
- **Decisions Agreed:**
  - Cap `make test` at 4 workers.
  - Warn with a window that stays open until you click OK, on macOS and on Ubuntu on Windows.
  - Warn at 10 minutes, restarting from zero after you answer a question or plan prompt.
  - Install the hook for everyone, but in a project install only with `HOOKS=1`.
  - Leave out a low CPU or memory warning, and timing of work the done checks hook triggers.
- **Assumptions:**
  - Ubuntu on Windows means WSL, the Windows Subsystem for Linux.
  - The work ships as two pull requests (PRs), with the test cap first.

## 3. Plan

| # | Step | Check | Status |
|---|---|---|---|
| 1 | Cap the workers in a new worktree. | `make test` passes on 4 workers, with timings. | ✅ Done |
| 2 | Raise the test cap PR. | Its CI checks pass and it merges. | ✅ Done |
| 3 | Write the hook, registration and tests. | Tests cover start, cancel, restart and one alert. | ✅ Done |
| 4 | Try it with a 5-second limit on this Mac. | You see one pop-up naming the project. | ✅ Done |
| 5 | Raise the hook PR. | Checks pass, and you see the pop-up on Ubuntu before merge. | 🔄 In progress |
