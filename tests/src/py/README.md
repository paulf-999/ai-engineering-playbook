# 🐍 tests/src/py

**Purpose:** what each test of the Python scripts in `src/py/` checks.

| Test | What it checks |
|---|---|
| 📖 [test_claude_run_readme_evals.py](test_claude_run_readme_evals.py) | The README evals runner briefs each reader with its persona and the README, keeps each persona's readers apart, and passes a persona only at a mean of 7 with no score under 6 |
| 🎯 [test_claude_run_trigger_evals.py](test_claude_run_trigger_evals.py) | The trigger evals runner picks the tagged scenarios, names the repo's skills and agents, and grades which one a run called |
| 🗂️ [test_claude_manage_plans.py](test_claude_manage_plans.py) | The plan manager lists plans by status, files each by its status line and the month in its name, archives scratch plans and drafts at 14 days, and never overwrites |
| 🫥 [test_find_missed_rules.py](test_find_missed_rules.py) | The missed rules script counts a miss only when a rule applied and never loaded, and skips sessions with no matching file, from before the start date or without rules |

## 🔎 Longer Tests

- 🧰 [test_claude_evals_common.py](test_claude_evals_common.py), shared eval helpers:
  - Pick the cases `CASE` names, copy the skills and agents, and build each scratch repo from its setup.
  - Render the transcript and capped diff the grader sees, and reject missing verdicts.
  - Set a permission mode only when asked, and delete only the scratch repo's projects/ folder.
- ⚖️ [test_claude_run_rule_evals.py](test_claude_run_rule_evals.py), rule A/B runner:
  - Cases name real rules, conditions differ only by the rule, and folder names hide case and condition.
  - Runs may edit files, the grader sees the diff, and failed runs print their reasons.
  - `RULE_EVALS_FILE` and `RULES_DIR` point it at a plugin user's cases and rules.
  - Its staged verdict stops early only on a clear result, then needs a one-sided Fisher p under 0.01.
- 🧪 [test_claude_run_behaviour_evals.py](test_claude_run_behaviour_evals.py), behaviour evals runner:
  - Picks the tagged scenarios, or only those `CASE` names, keeping their names out of the scratch folders.
  - Reports a crashed one without stopping the rest, resumes the session for a confirm reply, and checks `must_match` patterns.
- 🏛️ [test_claude_run_architecture_review.py](test_claude_run_architecture_review.py), architecture review runner:
  - Clones a repo without its untracked files, or copies a file, or a folder without `.env` files or followed symlinks.
  - Briefs each lens with only the scratch path, and keeps the other readers when one fails.
  - Splits and resolves each cited file, and ranks files by how many readers named them.
- ⚙️ [test_claude_render_settings.py](test_claude_render_settings.py), the settings renderer:
  - Escapes paths and stops for an unlisted hook.
  - Its template lists exactly the shipped hooks, and its deny rules match only the commands they should.
