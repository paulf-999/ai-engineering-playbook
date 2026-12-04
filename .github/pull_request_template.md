<!-- Replace or delete every [bracketed] placeholder line before you open the PR. Write each section for a reviewer with no prior knowledge of the change, and include only what they need to know to review it. Tick one Type checkbox and one Risk Level checkbox. -->

# :pencil2: Pull Request Summary

- [**Keyword:** what the change does, in up to 3 one-line bullets with up to 2 child bullets each, so it stays scannable.]
- [Link each GitHub issue or Jira ticket, and write "Closes #<number>" if it fixes a GitHub issue.\
  Use a full URL for each issue, ticket or PR it names.]

**:thinking: Why Is This Change Needed?**

- [The business reason first, otherwise the technical one, in up to 3 bullets of one line each.]

## :mag: (Optional) Additional Details

- [If needed, add context a reviewer can't get from the code changes, such as a known limitation or a planned follow-up.\
  Use up to 3 bullets of one line each.]

## :hammer_and_wrench: Type of PR Change

Choose one:

- [ ] :sparkles: **Feature**: Adds new functionality.
- [ ] :feather: **Trivial Change**: Minor change with minimal impact.
- [ ] :bug: **Bugfix**: Fixes an issue.
- [ ] :recycle: **Refactoring/housekeeping**: Restructures code or tidies repository.
- [ ] :book: **Documentation**: Adds or updates documentation.

---

## :eyes: Information for Reviewers

### :microscope: Testing: How Has This PR Been Tested?

[List the checks you ran yourself, not the automated tests that run on every PR.\
Add a row for each check, and keep each cell to two short lines so the table stays scannable.]

| Test | Expected Result | Actual Result | Test Result |
|:---|:---|:---|:---|
| [Link the file being tested and describe the test you ran.<br>E.g., "File: [orders.sql](<full GitHub URL>): Ran on last week's data"] | [Describe what should happen] | [Describe what did happen] | [✅, or ❌ if the results differ] |
| [Link the file and describe the test you'd run.<br>E.g., "File: [orders.sql](<full GitHub URL>): Ran on a year's data"] | [Describe what should happen] | [Describe why it wasn't tested] | ⏭️ |

### :traffic_light: Risk Level

> [!NOTE]
> **Ask:** if this change broke after merge, what harm would it do?

Choose one:

- [ ] 🟢 **Low-Risk**: Little: nobody else relies on what it changes. E.g., a README typo fix.
- [ ] 🟡 **Medium-Risk**: Some: others rely on it, but a revert fully undoes the harm. E.g., a new column or a fix to one model.
- [ ] 🔴 **High-Risk**: Lasting: a revert won't fully undo it, or it breaks others' work. E.g., a renamed column or sensitive data.

**:scroll: ADR (Architecture Decision Record) Needed?**

[Medium- or High-Risk change? Consider adding an ADR for it, following the [ADR guide](https://github.com/paulf-999/ai-engineering-playbook/blob/main/docs/adr/README.md).\
If it's not needed, write "ADR not needed:" then the reason. CI fails a High-Risk PR with neither.]
