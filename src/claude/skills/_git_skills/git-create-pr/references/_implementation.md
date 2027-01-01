# 🛠️ git-create-pr Implementation

**Purpose:** maps the skill's two phases to the files that hold their detail, so Claude knows what to read and in what order.

## 🔄 Phases

| Phase | What happens | Detail |
|---|---|---|
| **1 — Gather** | Read-only checks, then derive the branch, files to stage, commit message, PR title, body and labels | `_phase1_gather.md` |
| **2 — Wait First** | Show the full plan and wait for a `y`, only when one of the listed cases applies | `_phase2_execute.md` → Wait First |
| **2 — Execute** | Create the branch, stage files by name, commit, push, open the PR with `gh pr create` and end with a summary | `_phase2_execute.md` → Execution rules |

## 🚨 Error Handling

- **Missing Prerequisite:** stop before Phase 1 if `gh auth status` fails. A missing PR template isn't one, since `_phase1_gather.md` → No Template covers it.
- **Nothing to Commit:** stop in Phase 1 when the working tree is clean, unless `_phase1_gather.md` finds commits or a plan PR to ship.
- **Rejected Push or Failed `gh` Call:** follow `_phase2_execute.md` → Error recovery, which never force-pushes.
- **Over the PR Size Limit:** flag it, suggest a split and wait for the user's decision.
