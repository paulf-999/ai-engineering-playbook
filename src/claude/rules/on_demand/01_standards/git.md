# 🌿 Git

**Purpose:** how Claude uses git safely, in any repo, alongside each repo's own conventions.

## 📝 Commits

- 🎯 **Logical Boundary:** commit once a task is done and its checks pass, not after every edit, since follow-ups mean the work is still in flight.
- 📜 **Repo Conventions:** read each repo's `CONTRIBUTING.md` before creating a branch, and follow it and CI for branch names, commit messages and PRs, rather than a global copy.
- 🧩 **Flag Complex Operations:** say so before a stash, reset or cross-branch reconcile, and offer the simplest option, such as redoing a small edit.
- 🪜 **No Stacked PRs:** branch each PR from `main`, never from another open PR's branch, since squash-merging the first leaves the second merging into a dead branch.
- 🔢 **Check PR Numbers:** run `gh pr view <n>` before acting on a PR the user names by number.
- 🚫 **No Guessed Numbers:** cite a PR's number only once the PR exists, since other sessions open PRs too.

## 🔀 Shared Working Trees

- 🔍 **Unfamiliar Changes:** if `git status` shows files you didn't touch, stop and ask whose they are, since another session may be working in the same tree.
- 🧹 **Clean Index:** run a plain `git reset`, which only unstages, before staging each separate commit, so another commit's files can't slip in.
- 🌳 **Worktrees:** before your first edit or branch switch, move into your own `git worktree` if another session or sub-agent works in the same repo, so neither sees the other's changes.
  - **Signs:** the user mentions one, `ListAgents` shows another session in this repo, or commits or staged files appear that you didn't make.

## 🗑️ After Merging a PR

- 🌿 **Delete Short-Lived Branches:** once GitHub shows a PR you merged as merged, always delete its `feature`, `hotfix`, `bugfix` or `release` branch, such as `feature/add_login` or `release_1_2`, locally and on GitHub, without asking again.
  - **Check First:** compare each copy's latest commit with the PR's, from `gh pr view <n> --json headRefOid`, since comparing with `main` shows every commit as unmerged after a squash merge.
  - **Worktree First:** remove the branch's worktree if you made it, since git won't delete a branch that's checked out.
  - **Squash Merges:** use `git branch -D`, since git doesn't see a squash-merged branch as merged.
  - **Exception:** keep the branch and tell the user if it's the base of an open PR, or either copy has commits the PR didn't include.
- 🛡️ **Never Delete Long-Lived Branches:** keep `main`, `develop`, any protected branch and any other type of branch, even after merging a PR from one.

## 🔒 Safe Patterns

- 📍 **Use `git -C`:** write `git -C <repo> <command>` rather than `cd`, so later commands run in the right folder.
- ⚠️ **Untrusted Repos:** a repo's own config can run code even on `git status`, and its hooks run on commits, so ask before running git in one you didn't create or clone.

## 📞 Called By

This rule is invoked by:

- [`rules/always_on/01_standards/behaviour.md`](../../always_on/01_standards/behaviour.md), before any git command.
- [`hooks/git/hook_enforcement_worktree_edits.sh`](../../../hooks/git/hook_enforcement_worktree_edits.sh), when it blocks a session's first edit in a repo's main folder.
