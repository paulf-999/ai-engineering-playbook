# 🛠️ Authoring Skills

**Purpose:** how to [lay out](#-files), [set up](#-contract-settings), [describe](#️-name-and-description), [secure](#-safety) and [test](#-before-merging) a new skill, for its author. Write its contract first, which sets the scope. Part of the [authoring guide](../authoring_guide.md).

## 📁 Files

Only the first three stay at the root. The [Agent Skills spec](https://agentskills.io/specification) suggests the folder names:

| File or folder | What goes in it |
|---|---|
| 📜 `skill.contract.yaml` | [Settings](#-contract-settings), from its template |
| 📄 `SKILL.md` | About 60 lines, from `_templates/skills/SKILL.md.template` |
| 🧪 `evals.yaml` | [Evals](#-before-merging) |
| 📚 `references/` | Detail Claude reads while running, starting with `_implementation.md` |
| 🐚 `scripts/` | Code it runs |

## 📜 Contract Settings

- 🚧 **`not_for`:** what the skill doesn't do, which matters most.
- 🏷️ **`version`:** bump it in any PR changing the skill, the minor number for behaviour changes and patch for fixes, which CI checks.
- 🌱 **`maturity`:** set it here and in the group's `README.md` index, which a test compares.
- ✋ **`confirmation_required`:** `true` for anything irreversible or visible to others, such as a push, unless asking for the skill is approval, as with `git-create-pr`.

| `maturity` | Meaning |
|---|---|
| `experimental` | Being tried out |
| `stable` | Proven, so people can rely on it |
| `deprecated` | Due for removal, so people should stop using it |

An experimental skill, such as [`claude-kaizen`](../../../../src/claude/skills/_claude_skills/claude-kaizen/SKILL.md), also needs:

- 🚪 **Exit Test:** in a comment beside `maturity`, what makes it stable, and a review date.
- ⚠️ **Warning:** start its `SKILL.md` description with "Experimental:", and open each run a person starts with the exit test.

## 🗣️ Name and Description

- 🏷️ **Name:** follow [`claude_naming_patterns.md`](../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_naming_patterns.md), matching the folder name.
- 🗣️ **Description:** use the phrases people type to ask for it, and keep it short, since it loads in every session.
- 🔇 **Slash-Only:** for one people run on purpose, such as a periodic review, set `disable-model-invocation: true`, so its description costs no always-on context.
  - **Limit:** the field isn't in the spec, which [limits where else the skill works](../../../target_architecture/reference_material/core/agent_skills_spec.md#-what-it-means-for-this-repo).
- 📐 **Spec Check:** the `skills_ref` pre-commit hook checks each `SKILL.md` against the spec.
  - **Slash-Only Skills:** exempt them in its `exclude`, as `claude-kaizen` is, and check name and description by hand.

## 🔐 Safety

- 🔑 **Handling:** read secrets from the environment, validate input before it reaches a shell or API, and hard-code no paths.
- 💾 **Files It Writes:** keep any that a skill or hook saves in `_<name>/` in the Claude config directory, never in `memory/`.
- 📝 **Drafts:** in a skill that installs by default, say "save it as a draft, following any drafts rule your config has, and otherwise keep the temporary file", rather than naming `_drafts/`, which only an opt-in preference sets up.

## 🏁 Before Merging

- 🧪 **Evals:** cover its main triggers and one where it shouldn't fire. Tag every scenario, or nothing runs it:
  - **Trigger:** `trigger: <skill-or-agent>` or `trigger: none`, so `make evals` checks it.
  - **Behaviour:** `behaviour: true` too when its setup is local git state, so `make evals BEHAVIOUR=1` grades its assertions.
- 💬 **Top of `evals.yaml`:** list script tests and uncovered cases in a comment.
- 🚩 **Red Flags:** name any from the [evaluation criteria](../../../target_architecture/design_principles/02_evaluation_criteria.md) under the PR's Additional Details.
- 🏅 **Review:** have a fresh-context reviewer use a checklist for its type, modelled on the [rules checklist](../../../../maintenance/quality/quality_rubrics/_repo.md#-rules-and-tests-checklists).

Then set the contract's `test_coverage_level`:

| Level | When |
|---|---|
| `none` | No evals |
| `basic` | Trigger evals, with or without some `behaviour: true` evals |
| `comprehensive` | Behaviour evals check all main steps and stop conditions |
