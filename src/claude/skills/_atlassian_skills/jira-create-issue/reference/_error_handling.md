# 🆘 jira-create-issue Error Handling

**Purpose:** what Claude does when a pre-check or Jira call fails, so it never reports a ticket that doesn't exist.

- **No MCP Server:** if `getAccessibleAtlassianResources` fails or isn't available, tell the user to enable the Atlassian MCP server and restart Claude Code, then stop.
- **Permission Denied (403):** say the user lacks create-issue access to the project, and stop.
- **Unknown Issue Type or Field (400 Or 404):** look the project's fields up with `getJiraIssueTypeMetaWithFields`, and ask the user rather than retrying with a guess.
- **Assignee Not Found:** ask for the person's email or account ID, or leave the assignee as `< TODO >`.
- **Epic Not Found:** ask for the right epic key, or leave the parent as `< TODO >`, and never attach an unconfirmed epic.
- **Any Failure:** never report a key or link the MCP call didn't return.
