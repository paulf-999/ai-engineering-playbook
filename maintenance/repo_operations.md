# 🔧 Repo Operations

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** how to clear a blocked merge in this repo, add a workflow event and check an install safely.

| If | Go to |
|---|---|
| A PR conflicts on `context_cost.md` | [Context Cost Conflicts](#-context-cost-conflicts) |
| Every check passed, but GitHub won't merge | [Green PR That Won't Merge](#-green-pr-that-wont-merge) |
| A workflow needs a new trigger | [New Workflow Events](#-new-workflow-events) |
| Claude needs to check what an install would change | [Install Previews](#-install-previews) |

## 💰 Context Cost Conflicts

[`context_cost.md`](context_cost.md) is generated, so two open PRs that change `src/claude/` can conflict on it. Merge them one at a time. To fix a conflict:

1. Merge `main` into the branch.
2. Run `git checkout --theirs maintenance/context_cost.md`, then `make context_cost` and `git add maintenance/context_cost.md`.
3. Run `make test` and `pre-commit run --all-files`, then commit and push.

## 🚦 Green PR That Won't Merge

1. List the [`pr_governance.yml`](../.github/workflows/pr_governance.yml) runs with `gh run list --workflow pr_governance.yml --branch <branch>`.
2. If the newest was cancelled, run `gh run rerun <run-id>` and wait for it to pass.

Adding several labels at once starts several runs, and the newest can end up cancelled. GitHub then treats its required checks as missing, even though `gh pr checks` shows an earlier pass.

## 🎬 New Workflow Events

Before adding a new event, such as `release`, to a workflow, allow it under **Settings > Actions > Policies**, or GitHub blocks the workflow.

That policy allows only `pull_request`, `pull_request_target`, `push`, `schedule` and `workflow_dispatch`. It exists because GitHub blocks `pull_request_target` in public repos by default, and `pr_governance.yml` needs it.

## 📦 Install Previews

Claude never runs the real install, and the script refuses `YES=1` inside Claude Code. To check what it would change, Claude sets `CLAUDE_CONFIG_DIR` to a scratch folder, runs `make install` in a pseudo-terminal and answers `n`. That shows the target folder, the number of files and any it would replace, remove or move, and writes nothing there.
