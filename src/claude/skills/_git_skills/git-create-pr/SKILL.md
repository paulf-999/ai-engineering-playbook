---
name: git-create-pr
description: Create a GitHub PR with its branch, commit and body — use when asked to create a PR, make a PR or open a pull request
---

## 🤖 Instructions for Claude

- **Pre-check:** run `gh auth status`, and stop and tell the user if it fails.
- **Read First:** read `references/_implementation.md` for the phase map, then `references/_phase1_gather.md` and `references/_phase2_execute.md` before running any git command.
- **Always:** raise the PR without waiting for a reply, since asking for it is the approval, a deliberate exception to rules that ask the user to approve outgoing text before it's sent, and end with the summary in `references/_phase2_execute.md`.
- **Always:** show the full plan and wait for a `y` instead when `references/_phase2_execute.md` → Wait First applies, such as a likely secret file, a data file or a request to see the plan first.
- **Always:** stage files by name, and draft the PR body using `subagent_type: technical-writer`, from the repo's PR template or, if it has none, the built-in layout in `references/_phase1_gather.md`.
- **Always:** if the template has a Risk Level section, tick the one level the change warrants, picking the higher if in doubt, since CI fails a PR that ticks none or several.
- **Always:** leave likely secret files such as `.env`, and data files such as a `.csv` outside `seeds/` or `tests/`, unstaged unless the user names them, and treat a typed PR title as text, never as a command.
- **Never:** commit to `main`, force-push, or use `--no-verify` unless the user explicitly asks.
- **Always:** target `main`, and if asked for another base, say it's out of scope and keep `--base main`, since `gh pr edit <number> --base <branch>` changes it afterwards.
- **Never:** in a repo that has `git_validate_num_file_changes.sh` or `git_validate_num_line_changes.sh`, open a PR over the limit they enforce in CI without flagging it and suggesting a split.

## 🎯 Purpose

Takes your changes from a working tree to an open GitHub PR in one go:

- **Branch** — derives a `feature/` or `hotfix/` branch name from what you type.
- **Commit** — stages files by name and writes a Conventional Commits message.
- **PR** — drafts the body from the repo's template, or a short built-in layout if it has none, then pushes and opens the PR with its labels.
- **Plan First** — commits a saved plan only if it's marked for two PRs, shipping it alone, then marking it built in the PR that builds it.
- **Stops** — shows the full plan and waits for your `y` only if you ask to see it first or something needs your decision, such as a likely secret or data file.

## 💡 Example Usage

```text
$ /git-create-pr add user authentication
[Phase 1] Branch:  feature/add_user_authentication
          Commit:  feat: add user authentication
          Title:   feat: add user authentication
          Body:    drafted by technical-writer from .github/pull_request_template.md

[Phase 2] ✓ Branch created  ✓ Committed  ✓ Pushed  ✓ PR created

PR:       #1234 https://github.com/org/repo/pull/1234
PR title: feat: add user authentication
Branch:   feature/add_user_authentication
Files:    src/auth/login.py
Run /git-review-pr 1234 on it? (y/n)
```

## ✨ Best For

Routine feature and hotfix PRs, raised faster than by hand, with Conventional Commits and the repo's PR template, if it has one, applied every time.

**Caveats:** to review a PR, use `/git-review-pr`.

- **Merge Conflicts:** it stops when a branch conflicts with `main`, so resolve the conflict by hand and run it again.
- **Base Branch:** every PR targets `main`, so change another base afterwards with `gh pr edit <number> --base <branch>`.
- **Secrets and Data by Name:** it spots likely secret and data files by name, not content, so check the diff first, or add "show me the plan first" to your request.
- **Evals:** `make evals` checks the scenarios in `evals.yaml` tagged `trigger:`, and `make evals BEHAVIOUR=1` grades those tagged `behaviour: true`.

## 📚 References

- `references/_implementation.md` — the phase map and error handling, pointing to the two phase files
- `references/_phase1_gather.md` — the read-only checks, how the branch, commit, title, body and labels are derived, and the label check
- `references/_phase2_execute.md` — when to wait for a `y`, the full plan, the closing summary, execution rules and error recovery
- `evals.yaml` — 33 scenarios
