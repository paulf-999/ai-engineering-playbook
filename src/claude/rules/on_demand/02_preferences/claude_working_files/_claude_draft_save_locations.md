# 📝 Draft Save Locations

**Purpose:** where to save drafts and error write-ups, and how to name them.

- 📝 **Drafts:** write proposed content to `_drafts/<domain>/YYYY_MM_DD_<topic>.md` in your Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset), as an absolute path, before it goes to an external system.
- 🗺️ **Plans:** save a plan Claude will carry out, approved or not, in `_plans/` as [`claude_saved_plans.md`](../claude_saved_plans.md) sets out, and a proposal for other people under the domain it's going to, such as `confluence`.
- 🚨 **Errors:** write error details to `_drafts/errors/<domain>/YYYY_MM_DD_<topic>.md` there, as an absolute path.
- 🏷️ **Names:** lead with the date, then a snake_case topic, such as `2026_08_04_onboarding_plan.md`.

| Domain | Use for |
|---|---|
| 👥 `1on1` | One-to-one meeting notes and prep |
| 🏛️ `architecture_reviews` | Reports from blind architecture reviews |
| 📄 `confluence` | Confluence page drafts |
| ✉️ `email` | Email drafts |
| 🗂️ `general` | Anything that fits no other domain |
| 🎫 `jira` | Jira ticket drafts |
| 🗓️ `meetings` | Meeting notes and agendas |
| 💬 `teams` | Microsoft Teams message drafts |

## 📞 Called By

This rule is invoked by [`rules/always_on/02_preferences/claude_working_files.md`](../../../always_on/02_preferences/claude_working_files.md), before saving a draft or an error write-up.
