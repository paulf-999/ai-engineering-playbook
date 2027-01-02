# 📋 Templates Directory

**Purpose:** starting points for a new rule, skill, agent or script. Copy the one you need next to the file you're creating, and fill it in.

| Template | Starting point for |
|---|---|
| [`rule.md.template`](rule.md.template) | A new rule: H1, Purpose, sections and `Read on Demand` pointers |
| [`skills/SKILL.md.template`](skills/SKILL.md.template) | A new skill's `SKILL.md` |
| [`skills/skill.contract.yaml.template`](skills/skill.contract.yaml.template) | A skill's contract, filled in before its `SKILL.md` |
| [`AGENT.md.template`](AGENT.md.template) | A new agent's `AGENT.md` |
| [`preferences/TODO.md.template`](preferences/TODO.md.template) | The `_skill_data/claude_daily_focus/TODO.md` in your Claude config directory, for the TODO list preference |
| [`utils/template_bash_script.sh`](utils/template_bash_script.sh) | A new bash script, which sources `shell_utils.sh` from its own folder |
| [`utils/shell_utils.sh`](utils/shell_utils.sh) | The shell helpers that script uses, copied beside your scripts |

- 📥 **Installed:** `make install` installs only the templates other rules point to: `utils/`, and `preferences/TODO.md.template` with the preferences. The rest stay here.
- 🔠 **Names:** the `AGENT.md` and `TODO.md` templates are uppercase, like the files they produce.
