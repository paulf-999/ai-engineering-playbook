# 🛠️ Authoring Skills

**Purpose:** how to lay out, describe and test a new skill, as part of the [authoring guide](../authoring_guide.md).

- 📄 **SKILL.md:** about 60 lines from `_templates/skills/SKILL.md.template`, leaving longer detail to `references/`.
- 📜 **Contract:** a `skill.contract.yaml` from its template, written before `SKILL.md`, since it sets the scope.
- 🏷️ **Version:** bump the contract's `version` in any PR that changes the skill, the minor number for a behaviour change and the patch for a fix, which CI checks.
- 🌱 **Maturity:** set the contract's `maturity` and the same value in the group's `README.md` index, which a test compares.
  - **Experimental:** still being tried out, with an exit test in a comment beside it: what makes it stable, and a review date.
  - **Experimental Warning:** start its `SKILL.md` description with "Experimental:", and have it open each run a person starts with the exit test, as [`claude-kaizen`](../../../../src/claude/skills/_claude_skills/claude-kaizen/SKILL.md) does.
  - **Stable:** proven in use, so people can rely on it.
  - **Deprecated:** due to be removed, so people should stop using it.
- 🧪 **Coverage Level:** set the contract's `test_coverage_level` to `none` with no evals, `basic` with trigger evals, with or without some `behaviour: true` evals, or `comprehensive` once the behaviour evals check all its main steps and stop conditions.
- 📚 **Folders:** `references/` for the files Claude reads while running the skill, starting with `_implementation.md`, and `scripts/` for any code it runs, both named as the [Agent Skills spec](https://agentskills.io/specification) suggests. Keep only `SKILL.md`, `skill.contract.yaml` and `evals.yaml` at the root.
- 🏷️ **Name:** follow [`claude_naming_patterns.md`](../../../../src/claude/rules/on_demand/01_standards/claude_config/claude_naming_patterns.md), matching the folder name.
- 📁 **Files It Writes:** keep any that a skill or hook saves in `_<name>/` in the Claude config directory, never in `memory/`.
- 🚧 **Not For:** list in the contract's `not_for` what the skill doesn't do, since that boundary matters most.
- 🗣️ **Description:** use the phrases people type to ask for it, and keep it short, since every description loads in every session.
- 🔇 **Slash-Only:** set `disable-model-invocation: true` for a skill people run on purpose, such as a periodic review, since its description then costs no always-on context. The field isn't in the Agent Skills spec, which [limits where else the skill works](../../../target_architecture/reference_material/core/agent_skills_spec.md#-what-it-means-for-this-repo).
- 📐 **Spec Check:** the `skills_ref` pre-commit hook checks each `SKILL.md` against the [Agent Skills spec](https://agentskills.io/specification), so exempt a slash-only skill in the hook's `exclude`, as `claude-kaizen` is. An exempt skill gets no spec checks, so check its name and description by hand.
- ✋ **Confirm First:** set `confirmation_required: true` for anything irreversible or visible to others, such as a push, unless asking for the skill is itself the approval, as with `git-create-pr`.
- 🔐 **Safety:** read secrets from the environment, validate input before it reaches a shell or API, and hard-code no paths.

## 🏁 Before Merging

- 🧪 **Evals:** add evals that cover its main triggers and one case where it shouldn't fire, tagging each with `trigger: <skill-or-agent>` or `trigger: none` so `make evals` checks it. Tag a scenario `behaviour: true` too when its setup is local git state, so `make evals BEHAVIOUR=1` grades its assertions. Tag every scenario, since nothing runs an untagged one, and name any script tests and uncovered cases in a comment at the top of `evals.yaml`.
- 🚩 **Red Flags:** name any from the [evaluation criteria](../../../target_architecture/design_principles/02_evaluation_criteria.md) under the PR's Additional Details.
- 🏅 **Review:** have a fresh-context reviewer check it against a checklist for its type, modelled on the [rules checklist](../../../../maintenance/quality/quality_rubrics/_repo.md#-rules-and-tests-checklists).
