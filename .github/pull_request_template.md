<!-- Replace or delete every [bracketed] placeholder line before you open the PR. Mark one row in each of the Type and Risk Level tables with ✅ in its first cell, and leave the reviewer checkboxes for the reviewer to tick. -->

# :pencil2: Pull Request Summary

- [**Keyword:** what the change does. Use up to 3 bullets, each one line with a bold keyword, and child bullets for detail.]
- [Link each issue or PR it names with a full GitHub URL, and write "Closes #<number>" if it fixes an issue.]

## :mag: (Optional) Additional Details

- [If needed, add context the diff won't show, in up to 3 bullets of one line each.]

## :thinking: Why Is This Change Needed?

- [The problem it solves, in up to 3 bullets of one line each.]

## :hammer_and_wrench: Type of PR Change

Choose one:

| | Type | Meaning |
|:---|:---|:---|
| | :sparkles: **Feature** | Adds new functionality. |
| | :feather: **Trivial Change** | Minor change with minimal impact. |
| | :bug: **Bugfix** | Fixes an issue. |
| | :recycle: **Refactoring/housekeeping** | Restructures code or tidies repository. |
| | :book: **Documentation** | Adds or updates documentation. |

## :eyes: Information for Reviewers

### :white_check_mark: Review Checklist

- [ ] [Up to 3 checks only this PR needs, each one line linking to the lines to look at.]

### :traffic_light: Risk Level

> [!NOTE]
> **Ask:** if this change broke after merge, what harm would it do?

| | Level | Meaning |
|:---|:---|:---|
| | `low-risk` | Changes only things nobody else relies on.<br>E.g., a README typo fix. |
| | `medium-risk` | Others rely on it, but a revert fully undoes it.<br>E.g., a new column or a fix to one model. |
| | `high-risk` | A revert won't fully undo it or could break others' work.<br>E.g., a renamed column or sensitive data. |

### :microscope: Testing: How Has This PR Been Tested?

[Skip checks CI already runs, such as the test suite. One row is fine, and keep each cell to one short line.]

| Test | Expected result | Actual result | Test result |
|:---|:---|:---|:---|
| [Linked file, then the test you ran, such as "[pull_request_template.md](<full GitHub URL>): ran the check with two levels marked"] | [What should happen] | [What did happen] | [✅, or ❌ if the results differ] |
| [Linked name of anything you couldn't check, and the test you'd have run] | [What should happen] | [Not tested, and why not] | ⏭️ |
