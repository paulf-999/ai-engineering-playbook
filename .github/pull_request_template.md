<!-- Replace or delete every [bracketed] line before you open the PR. -->

# :pencil2: Pull Request Summary

- [What the change does, in one sentence of about 20 words or up to 3 bullets.]
- [Link each issue or PR it names with a full GitHub URL.]

## :thinking: Why Is This Change Needed?

- [The problem it solves, as up to 3 bullets of about 15 words each.]
- [Write "Closes #<number>" if it fixes an issue.]

## :hammer_and_wrench: Type of PR Change

Choose one:

- [ ] :sparkles: **Feature**: Adds new functionality.
- [ ] :feather: **Trivial Change**: Minor change with minimal impact.
- [ ] :bug: **Bugfix**: Fixes an issue.
- [ ] :recycle: **Refactoring/housekeeping**: Restructures code or tidies repository.
- [ ] :book: **Documentation**: Adds or updates documentation.

## :eyes: For Reviewers

- [Where to start and what to focus on, in one or two bullets.]

### :traffic_light: Risk Level

Choose one, by the harm a failure could do, picking the higher if in doubt:

- [ ] `low-risk`: changes nothing anyone uses, such as docs, tests or comments.
- [ ] `medium-risk`: changes something others use, but a revert fully undoes it, such as a new column or a fix to one model.
- [ ] `high-risk`: a revert won't fully undo it, or it could break others' work, such as a renamed column or sensitive data.

### :scroll: Architecture Decision Record

- [Sets a rule or design others must follow, or ticked `high-risk`? Link its ADR from `docs/adr/log/`, as the [ADR guide](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/adr/README.md) explains, or write "No ADR: " and the reason.]
- [Otherwise write "Not needed".]

### :microscope: Testing: How Has This PR Been Tested?

- [Say what you proved works, in plain words a reviewer who hasn't read the code would follow, not test names or internals.]
- [Write up to 4 bullets, as "Checked: <what> → Result: <what happened>", with any command in backticks at the end.]
- [Example: "Checked: order totals before and after the change → Result: unchanged (`make test`)".]
- [Skip checks CI already runs, and add "Not tested: <what>, because <reason>" for anything you couldn't check.]

### :mag: (Optional) Additional Details

- [Up to 3 bullets of about 20 words each, giving only what the diff won't show, such as caveats or follow-ups.]
- [Link an issue or doc for anything longer, and delete this section if there's nothing.]

## :robot: (Optional) Claude: Plan

- [Shows the Claude plan this PR was built against, per Anthropic's [AI-native SDLC course](https://academy.claude.com/courses/ai-native-sdlc-playbook).]
- [Include this section only if you built the PR from a saved Claude plan.]
- [A saved plan is the intent.md, spec.md and plan.md files that `make list_plans` shows.]
- [If you include it, fill it in from the skeleton in the comment below. If not, delete this section, unless the PR changes src/claude/: then write "No saved plan: " and the reason.]

<!-- Extra sections, which reviewers check:
- Does this PR build a saved plan (intent.md, spec.md and plan.md, which `make list_plans` lists)? In any PR, whatever
  it changes, add "## :robot: Claude: Plan" so a reviewer can check the diff against the approved plan. With no saved
  plan for this PR, leave the section out, unless the PR changes src/claude/, when it holds only the line
  "No saved plan: " and the reason. Otherwise, copy the skeleton below and replace each <placeholder>:
  - In the intent.md, spec.md and plan.md menus, paste each file as it stands, but leave out plan.md's progress notes,
    and any home folder paths or private details from all three files.
  - In the measures menu, write "not recorded" rather than an estimate, and replace each "pending" before merging.
  - In the governance menu, write "none" for an empty bullet.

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

- Changes src/claude/CLAUDE.md, or a file in src/claude/rules/always_on/ or src/claude/hooks/? Also add
  "## :balance_scale: Claude: Evaluation Criteria". Open it with the line
  "This PR was checked against the following [evaluation criteria](<link>):", linking to
  https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/target_architecture/design_principles/02_evaluation_criteria.md
  Then put one bullet per red flag, as "- 🚩 **<keyword>:** <file or issue>; <decision and why>.", or the single line
  "No red flags.", in "<details><summary>Show red flags</summary> ... </details>", keeping the heading outside it. -->
