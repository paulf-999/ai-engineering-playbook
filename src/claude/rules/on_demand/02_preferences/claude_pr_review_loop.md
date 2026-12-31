# 🔁 PR Review Loop

**Purpose:** how Claude reviews and fixes a new pull request (PR) in a capped loop, and which PRs get a single review instead.

## 🎚️ Pick the Tier

Show one of these as the `Review:` line in `git-create-pr`'s plan or closing summary, which the user can change:

| Tier | When | What runs |
|---|---|---|
| 🪶 `Review: once` | 25 changed lines or fewer, counting additions plus deletions, and no risky paths | One review with no fixes, then Finish, or the loop if a theme scores below 8 |
| 🔁 `Review: loop (max 1 fix round)` | Every other PR | The loop below |

- ⚠️ **Risky Paths:** hooks, scripts, CI workflows, install code, settings, dependencies and security code, such as authentication, permissions or secret handling, always loop.
- ✋ **Approval:** asking for the PR approves the tier and posting its final review, and on a loop also covers its fix commits and normal pushes to the PR branch, with no prompt for each. Merging still needs the user's go-ahead.

## 🔁 Run the Loop

A single review runs step 1 alone, and a loop runs these steps each round, with at most 1 fix round, so 2 reviews:

1. **Review:** run `git-review-pr <number> --dry-run`, and answer its "address any of these?" prompt with `n`.
   - **First Round:** use a fresh reviewer that isn't told earlier scores or findings.
   - **Second Round:** run the skill's scoped re-review, which checks the fixes and makes anything new outside them a Could, unless its theme scores below 8.
     Pass it round 1's saved draft, as the earlier findings, and round 1's reviewed `headRefOid`.
2. **Leave or Decline:** list each Could (optional) without fixing it, unless the review marks it as lifting a theme's score, and decline a finding that's wrong or that the user has already decided, with a reason, rather than padding the PR.
3. **Check the Stops:** finish if one below applies.
4. **Fix:** make the smallest change for each Must (blocking) and Should (important) finding left, and each Could the review marks as lifting a score, such as "(lifts Testing to 9)", to bring every theme as close to 10 as one round can.
5. **Push:** rerun the repo's checks, then commit and push to the PR branch, never to `main` and never with force.

## 🛑 Stop

- ✅ **Clean Exit:** no Must or Should findings are left, counting a declined one as settled, except a Must the user hasn't decided. In the first round, no Could marked as lifting a score is left either.
- 🔢 **Cap:** the second review is done, so anything left goes to the user.
- ❌ **Failed Check:** a check fails without an obvious fix.
- 🧭 **Scope:** a fix would change the PR's scope, so ask the user first.

## 🏁 Finish

- 📄 **PR Body:** refresh it if a fix made it inaccurate.
- ⏳ **CI:** wait for it to finish.
- 🚦 **Merge Bar:** merge only once every scored theme is at least 8, ignoring any N/A, even if the user has already allowed the merge. If one is lower, say which and what would lift it, then ask the user.
- 📊 **Report:** give the exit reason, first and last scores per theme, declined findings with reasons, and what's left.
- 🔗 **Merged PRs:** in a message reporting a PR you merged, put its link after any next steps and before any closing question.
- 🗣️ **Plain Words:** in the report and every progress update, including each round's, say what each finding is and why it's fixed, declined or left, so a reader who doesn't know this rule can follow, and end each reason with its source as "(rule origin: `<file>`)".
  - **Example:** write "I'm leaving an optional suggestion to reword one line, since it wouldn't lift a score (rule origin: `claude_pr_review_loop.md`)", not "leaving Could #1, as the loop allows".
- 📬 **Posting:** on every PR, post the final review's saved draft with `git-review-pr`'s posting script, which checks it for secrets, before any merge, and link it in the report. If the check flags anything, post and merge nothing until the user decides. Asking for the PR is the approval `git-review-pr` asks for, a deliberate exception to showing the user each comment before it's sent.
- 🔍 **Read-Back:** read the whole draft before posting, then read the posted comment back, and if it differs from the reviewer's text, update the same comment through the posting script.

## 📞 Called By

This rule is invoked by [`rules/always_on/02_preferences/claude_pr_review.md`](../../always_on/02_preferences/claude_pr_review.md), before running `git-create-pr`.
