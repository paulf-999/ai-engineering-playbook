# 📝 Authoring Rules

**Purpose:** how to place, write, wire up and check a new rule, as part of the [authoring guide](../authoring_guide.md).

- 🚪 **Pick the Tier:** `always_on/` only for a rule every task needs while the always-on budget holds, `path_scoped/` with a `paths:` setting for a rule tied to one kind of file, and `on_demand/` for everything else, and whenever you're unsure.
- 🧭 **Pick the Kind:** put the rule in the `01_standards/` or `02_preferences/` folder its kind needs, a team convention in a `_team_conventions` file beside the standard it extends, or a style guide in `style_guides/`, sorted as [rule kinds](_rule_classification.md) sets out, and point to a preference only from another preference.
- 👉 **Pointers:** reach an on-demand file with a bullet in a `## 📚 Read on Demand` section at the end of the file, naming its path, in your Claude config directory, as a link to the file's place in the repo, and when to read it, or name it in a hook's block message.
- 📞 **Called By:** end each on-demand rule with a `## 📞 Called By` section that starts "This rule is invoked by", linking each file that names it, rules first, and copying its trigger, so a reader can trace it back.
- 🆕 **New-File Gap:** a path-scoped rule loads only once a matching file is open, so point to it on demand too, for the first file of its kind.
- 🧩 **Children:** name each child in its parent, and keep links to other files in those pointer lines rather than a Related section.
- 🧪 **Test the Pointer:** run a lean session on a matching task, and check Claude reads the file before acting.
- 📁 **Files a Hook Writes:** follow the [skills page](_authoring_skills.md).
- 🛡️ **Before Merging:** a rule backed by a hook, test or CI check gets a test in `tests/`, and an always-on rule is checked against the [evaluation criteria](../../../target_architecture/design_principles/02_evaluation_criteria.md).
- 🧪 **Proof:** to show a rule changes what Claude does, add a case to `rules/evals.yaml` and run `make evals RULES=1`, which runs it with and without the rule.
- 🔁 **Trial:** it then faces the [Is it working?](../../../target_architecture/design_principles/02_evaluation_criteria.md#-is-it-working) checks.
