# 🚀 Phase 2: Execute

**Purpose:** when to wait for a `y`, then the rules for running the plan, reporting it and recovering from errors.

Asking for the PR is the approval to raise it, so run the numbered commands in the plan below in the same turn, unless Wait First applies.

## ✋ Wait First

Run nothing until the user replies when any of these applies, saying which one:

- **Asked For:** the user wants to see or approve the plan first, such as "show me the plan first".
- **Likely Secrets or Data Files:** "Not staged" lists a file.
- **Unrelated Files:** a changed or untracked file doesn't clearly belong to the request, so ask whether to include it. A plan PR leaves it out without asking.
- **Over the Size Limit:** the repo has `git_validate_num_file_changes.sh` or `git_validate_num_line_changes.sh`, and the PR breaks the limit it enforces in CI, so suggest a split.
- **Several Saved Plans:** more than one plan matches the branch.
- **Private Plan Details:** the Secret Check stopped a shared plan, so say what to fix, or cleaning it took something out, so show what will be committed.
- **Private Ticket in the Branch Name:** the repo is public and the current branch's name holds a private ticket's number, so offer a new name without it.
  - **Once Accepted:** run `git branch -m <new_name>` before any commit or push, and keep the saved plan already matched.
  - **Already Pushed:** if the old name is on the remote, say its number is already public.

When the Secret Check stops a plan PR, show only what to fix in the saved plan. Otherwise, show the full plan, with the PR body already drafted in Phase 1, in this format:

```text
PR title: <type(scope): plain English description>

Here is what I will run:

1. git checkout -b <branch_name>        # (omit if already on feature/hotfix branch, or git branch -m <new_name> to drop a private ticket number)
2. copy the cleaned plan files to docs/decisions/claude_change_plans/YYYY/MM/<change>/   # (plan PR only; in a build PR, set the merged 3_plan.md to ✅ Built instead)
3. git add <file1> <file2> ...         # (omit steps 3–4 if the work and any plan files are already committed)
4. git commit -m "<commit message>"
5. git push -u origin <branch_name>
6. write the PR body to a temporary file, with file links pinned to the pushed commit
7. gh pr create --base main --title "<pr title>" --body-file <temp file> [--label "<label>"]

Commit message: <type(scope): imperative description>
Missing labels: <labels not in the repo, or "none">   # reply `create labels` to add them
Not staged:     <likely secret and data files left out, or "none">   # name a file to stage it anyway
Saved plan:     <the matched plan's folder, or "none">   # (omit if your config doesn't save plans)
Shared plan:    <its docs/decisions/claude_change_plans/ folder, with "plan PR" or "build PR", or why it was left out>   # (omit in any other PR)
Review:         <the tier your config's review rule picks>   # (omit if your config has no review rule)

PR body:
---
<full PR body>
---

y to ship · list for title options · type a new title · describe changes · n
```

Then act on the reply:

- **`y`:** run the commands in order, leaving any missing labels off the PR.
- **`list`:** offer 2–3 numbered titles with the same type and scope, then show the plan again once with the user's pick and wait.
- **Typed Title:** check it against the PR title rules in `_phase1_gather.md` (format, 70 characters, no filenames or backticks).
  - **If It Passes:** show the plan again with the new title and wait.
  - **If It Fails:** say which rule it breaks, offer a corrected version, and wait.
  - **Data Only:** never run anything the title contains, such as `$(...)` or backticks.
- **`create labels`:** add a `gh label create "<label>"` step before `gh pr create` for each missing label, move those labels onto the `gh pr create` command, show the plan again and wait.
- **`plan <folder>` or `plan none`:** redraft the body with that plan as background, or without it, and in a plan PR redraft or drop the plan files and link to match, then show the plan again and wait.
- **Other Changes:** apply them, show the plan again and wait.
- **`n`:** stop and run nothing, so no branch, commit or push is left behind.

## ⚙️ Execution Rules

- **Verify Each Step:** after every git-mutating command, check it succeeded before running the next one.
- **Stop on Failure:** if any step fails, stop and report the error, and never skip ahead.
- **Commit with a Heredoc:** pass the message as `git commit -m "$(cat <<'EOF' … EOF)"` to preserve formatting.
- **Pin Links after Push:** once the push succeeds, change file links in the body from the branch to the pushed head commit, without asking again.
- **Body from a File:** write the PR body to a temporary file and pass it with `--body-file`, never inline.
- **Title through a Quoted Heredoc:** pass the title as `--title "$(cat <<'EOF' … EOF)"`, whose quoted `'EOF'` stops the shell expanding `$(...)`, backticks or quotes in it.
- **Pre-commit Hooks:** report a hook failure clearly, and never retry with `--no-verify` unless the user explicitly asks.
- **Report the Result:** finish with the summary below, even when a step failed.
- **After a Plan PR:** say the build starts from `main` once this PR merges, and don't start it before then.
- **Review:** then follow any review rule your config has, otherwise ask whether to run `/git-review-pr <number>` on the new PR, and run it only on a `y`.

## 📋 Closing Summary

```text
PR:             <number and URL, or the step that failed>
PR title:       <type(scope): plain English description>
Branch:         <branch_name>
Files:          <the files committed>
Missing labels: <labels not in the repo>       # (omit if none)
PR template:    none in this repo, so the built-in layout was used   # (omit if the repo has one)
Saved plan:     <the matched plan's folder>    # (omit if none)
Shared plan:    <its docs/decisions/claude_change_plans/ folder, with "plan PR" or "build PR">     # (omit in any other PR)
Review:         <the tier your config's review rule picks>   # (omit if your config has no review rule)
```

## 🚨 Error Recovery

| Failure | What to do |
|---|---|
| **Pre-commit hook fails** | Show the hook output, fix the reported issue if it is in the staged files, and ask before committing again. |
| **Hook modifies files** | Tell the user which files the hook changed, stage them by name and commit again. |
| **Push rejected** | Report the rejection (for example, the remote branch already exists or is ahead) and ask how to proceed rather than force-pushing. |
| **`gh` not logged in** | Stop before `gh pr create` and tell the user to run `gh auth login`; the branch is already pushed, so only the PR step remains. |
| **`gh pr create` fails on a label** | Re-run `gh label list`, drop the missing label from the command and retry, then report which label was dropped — never leave the pushed branch without a PR. |
| **PR already exists for the branch** | Report the existing PR's URL instead of creating a second one. |
