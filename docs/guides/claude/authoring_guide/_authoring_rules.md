# 📝 Authoring Rules

**Purpose:** how to [place](#-pick-the-folder), [wire up](#-wire-it-up) and [check](#-check-it) a new rule, for its author. Part of the [authoring guide](../authoring_guide.md).

## 🚪 Pick the Folder

The tier folder sets when it loads:

| Tier | Use it for |
|---|---|
| 🔒 `always_on/` | Only rules every task needs, while its budget holds |
| 📂 `path_scoped/` | Rules for one file type, with a `paths:` setting |
| 📚 `on_demand/` | Everything else, and whenever you're unsure |

Inside it, standards go in `01_standards/`, preferences in `02_preferences/`, style guides in `style_guides/`, and a team convention in a `_team_conventions` file beside the standard it extends, sorted by [kind](_rule_classification.md).

## 👉 Wire It Up

- 📚 **Pointers:** name an on-demand file in a hook's block message, or in a `## 📚 Read on Demand` bullet ending the file that needs it.
  - **Bullet:** give its path in your Claude config directory, linked to its place in the repo, and when to read it.
  - **Preferences:** only another preference points to one.
- 📞 **Called By:** end each on-demand rule with a `## 📞 Called By` section starting "This rule is invoked by", so readers can trace it back.
  - **Callers:** link each file that names it, rules first, and copy its trigger.
- 🆕 **New-File Gap:** point to a path-scoped rule on demand too, for the first file of its kind, as it loads only once one is open.
- 🧩 **Children:** name each child in its parent.
  - **Other Links:** keep them in those pointer lines, not a Related section.
- 📁 **Files a Hook Writes:** follow the [skills page](_authoring_skills.md).

## 🧪 Check It

- 🧪 **Test the Pointer:** in a lean session on a matching task, check Claude reads it before acting.
- 🛡️ **Before Merging:** a rule backed by a hook, test or CI check gets a test in `tests/`.
- 🔒 **Always-On Rules:** check against the [evaluation criteria](../../../target_architecture/design_principles/02_evaluation_criteria.md).
- 📈 **Proof:** to show it changes what Claude does, add a case to `rules/evals.yaml` and run `make evals RULES=1`, which tests with and without the rule.
- 🔁 **Trial:** it then faces the [Is it working?](../../../target_architecture/design_principles/02_evaluation_criteria.md#-is-it-working) checks.
