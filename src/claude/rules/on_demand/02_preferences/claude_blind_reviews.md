# 🙈 Blind Reviews

**Purpose:** how to get an unprimed score from a reviewer, a model given only the file and a rubric, so your own framing doesn't inflate the result.

## 📝 Brief and Setup

- ✂️ **Minimal Brief:** give only the file path, the rubric path and a one-line task, with no summary of the rubric or house style.
- 🧊 **No Context:** run each reviewer as its own `claude -p --safe-mode` process from a fresh clone, with read-only `--allowedTools` and the prompt on stdin.
- 🚫 **No Subagents:** never use an in-session subagent as a reviewer, since it loads your config.
- 🔁 **Circular Rubrics:** add a separate critique reviewer when the file being scored is itself a rubric.

## 🏁 Rounds and Results

- 🧮 **Three Reviewers:** run 3 reviewers in parallel, each in its own clone, and record the median for each theme.
- ⚡ **Fast Rounds:** use narrow Sonnet reviewers that report only blocking and should-fix issues.
- 🛑 **Round Cap:** stop after 2 rounds, as [Trials](claude_loops_and_batches.md#-trials) sets out.
- 🤖 **Not Human:** say in the write-up that the reviewers were models.

## 🏷️ Naming

- 🕵️ **Test New Names:** when naming several files at once, give 3 cold readers (`claude -p --safe-mode --max-turns 1`) their contents without titles or filenames, and keep the names they agree on.

## 📞 Called By

This rule is invoked by [`rules/always_on/02_preferences/claude_working_habits.md`](../../always_on/02_preferences/claude_working_habits.md), before a blind review or naming several files.
