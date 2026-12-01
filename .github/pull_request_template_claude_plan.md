# :robot: Claude: Plan Section

**Purpose:** the skeleton for the PR template's Claude: Plan section, and the rules for filling it in.

## :clipboard: Rules

- Does this PR build a saved plan (intent.md, spec.md and plan.md, which `make list_plans` lists)? In any PR, whatever
  it changes, add "## :robot: Claude: Plan" so a reviewer can check the diff against the approved plan. With no saved
  plan for this PR, leave the section out, unless the PR changes src/claude/, when it holds only the line
  "No saved plan: " and the reason. Otherwise, copy the skeleton below and replace each `<placeholder>`:
  - In the intent.md, spec.md and plan.md menus, paste each file as it stands, but leave out plan.md's progress notes,
    and any home folder paths or private details from all three files.
  - In the measures menu, write "not recorded" rather than an estimate, and replace each "pending" before merging.
  - In the governance menu, write "none" for an empty bullet.

## :card_index_dividers: Skeleton

```markdown
## :robot: Claude: Plan

This PR was built against this Claude plan, per Anthropic's [AI-native SDLC course](https://academy.claude.com/courses/ai-native-sdlc-playbook).

<details><summary>Show Claude plan</summary>

**What Is `intent.md`?**
It describes the problem being solved, and how we'll know the change worked.

<details><summary>Show intent.md</summary>

<intent.md>

</details>

**What Is `spec.md`?**
It describes what changes and what's left out.

<details><summary>Show spec.md</summary>

<spec.md>

</details>

**What Is `plan.md`?**
It lists the decisions agreed, the steps to build the change, and the check that proves each step.

<details><summary>Show plan.md</summary>

<plan.md>

</details>

**What Are the Measures?**
They show how the work went, such as planning time, test results and rework.

<details><summary>Show measures</summary>

| Measure | Value |
|---|---|
| Time to a saved intent | <intent.md: Saved minus Started, the time of the first conversation> |
| Intent edits after the spec | <intent.md: Edits after Spec> |
| Spec edits after the plan | <spec.md: Edits after Plan> |
| Diff matches the plan | <yes, or each departure> |
| Checks run | <each command and its result> |
| First-pass CI | <pending, then the first commit's result> |
| Rework | <pending, then the number of commits after the PR opened> |

</details>

**What Is Governance?**
It records who approved the plan, plus any policy conflicts, risks and open questions.

<details><summary>Show governance</summary>

- **Approved By:** <role, never a name>
- **Policy Conflicts:** <each conflict>
- **Risks:** <each risk>
- **Open Questions Carried Forward:** <each question>

</details>

</details>
```
