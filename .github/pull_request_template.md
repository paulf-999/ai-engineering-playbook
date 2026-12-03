<!-- Replace or delete every [bracketed] placeholder line before you open the PR, but tick the - [ ] checkboxes rather than delete them. -->

# :pencil2: Pull Request Summary

- [**Keyword:** what the change does. Use up to 3 bullets, each one line with a bold keyword, and child bullets for detail.]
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

Instructions for reviewers:

- [**Changes:** the linked file it changes, and what that file is for, for someone new to it.]
- [**Check:** what a reviewer should check, and why.]
- [**Where:** links to the exact lines to start at.]

### :traffic_light: Risk Level

> [!NOTE]
>
> - **Ask:** if this change broke after merge, what harm would it do?
> - **Mark:** ✅ in one row. Torn between two levels? Pick the riskier one.

| | Level | Meaning |
|:---|:---|:---|
| | `low-risk` | Changes only things nobody else relies on.<br>E.g., a README typo fix. |
| | `medium-risk` | Others rely on it, but a revert fully undoes it.<br>E.g., a new column or a fix to one model. |
| | `high-risk` | A revert won't fully undo it or could break others' work.<br>E.g., a renamed column or sensitive data. |

### :microscope: Testing: How Has This PR Been Tested?

[Skip checks CI already runs, such as the test suite. One row is fine, and keep each cell to about 10 words.]

| What was tested | Test | Expected result | Actual result | Test result |
|:---|:---|:---|:---|:---|
| [Type and linked file path, such as "PR template:<br>[.github/pull_request_template.md](<full GitHub URL>)"] | [The test you ran, such as "Ran the check with two levels marked"] | [What should happen] | [What did happen] | [✅, or ❌ if the results differ] |
| [Linked name of anything you couldn't check] | [The test you'd have run] | [What should happen] | [Not tested, and why not] | ⏭️ |

### :scroll: Architecture Decision Record (ADR)

[Sets a rule or design others must follow, or ticked `high-risk`? Link its ADR from `docs/adr/log/`, as the [ADR guide](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/adr/README.md) explains, or write "No ADR: " and the reason. Otherwise write "Not needed" and the reason. Either way, one line with no bullet.]

### :mag: (Optional) Additional Details

- [Up to 3 bullets of about 20 words each, giving only what the diff won't show, such as caveats or follow-ups.]
- [Link an issue or doc for anything longer, and delete this section if there's nothing.]

## :robot: Claude: Plan

- [Built from a saved Claude plan (the intent.md, spec.md and plan.md files that `make list_plans` shows)? Fill this in from the skeleton in `.github/pull_request_template_claude_plan.md`.]
- [No saved plan, but the PR changes src/claude/? Write "No saved plan: " and the reason. Otherwise delete this section.]

## :balance_scale: Claude: Evaluation Criteria

- [Changes src/claude/CLAUDE.md, or a file in src/claude/rules/always_on/ or src/claude/hooks/? Fill this in as `.github/pull_request_template_claude_eval_criteria.md` sets out. Otherwise delete this section.]
