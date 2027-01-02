# 🧩 Agent Skills: The Open Skill Format

**Purpose:** what a skill must do to meet Agent Skills, the open format Claude Code and other agents load, for anyone writing or reviewing one here. Use it to check names, fields or sizes. One of this repo's [reference summaries](../README.md).

## 📋 Executive Summary

- 📐 **What It Is:** an open standard for packaging a skill as a folder with a `SKILL.md` file, first developed by Anthropic.
- 💡 **Core Idea:** agents load only each skill's name and description at startup, and read the rest when a task needs it.
- 🏷️ **Names:** a skill's `name` uses lowercase letters, digits and hyphens, and matches its folder.
- 🎯 **For This Repo:** it's why skill names here use hyphens, and it caps what a `SKILL.md` should hold.

## 📋 The Pages Say

[Two pages](#-source) make these points, by section:

- 🏛️ **Origin:** the format "was originally developed by Anthropic, released as an open standard", and is open to contributions (overview, "Open development").
- 🏷️ **`name`:** 1–64 characters, only `a-z`, `0-9` and hyphens, with no leading, trailing or doubled hyphen, and it "must match the parent directory name" (spec, "`name` field").
- 🗣️ **`description`:** up to 1,024 characters, saying what the skill does and when to use it, with keywords that help agents spot the task (spec, "`description` field").
- 🧾 **Six Fields:** `name` and `description` are required, and `license`, `compatibility`, `metadata` and `allowed-tools` are optional (spec, "Frontmatter").
- 🪜 **Progressive Disclosure:** about 100 tokens of metadata load at startup, a body under 5,000 tokens loads on use, and other files load only when needed (spec, "Progressive disclosure").

### ➕ Also on the Pages

- 📏 **Size:** keep `SKILL.md` under 500 lines, and keep file references one level deep (spec, "Progressive disclosure" and "File references").
- 📁 **Folders:** `scripts/` for code, `references/` for extra documentation and `assets/` for static files are recommended, not required (spec, "Optional directories").
- ✅ **Validation:** the `skills-ref validate` tool checks the frontmatter and naming rules (spec, "Validation").

## 🎯 What It Means for This Repo

This section is this repo's reading, not the pages':

- 🏷️ **Naming:** the [naming standards](../../../../src/claude/rules/always_on/01_standards/naming_standards.md) make skills an exception to snake_case because of the `name` rule.
- 🧾 **House Fields:** this repo's [skill template](../../../../src/claude/_templates/skills/SKILL.md.template) uses only the spec's fields, so a strict validator accepts it.
- 🔇 **Exception:** `claude-kaizen` and `claude-daily-focus` also set `disable-model-invocation`, a [Claude Code field](https://code.claude.com/docs/en/skills#using-skill-frontmatter-outside-claude-code) that keeps them slash-only, so a strict validator and claude.ai uploads reject them.
- ⚠️ **Limit:** the standard covers skills only, and says nothing about agents.

## 🔗 Source

- 🏠 **Overview:** [Agent Skills overview](https://agentskills.io/home), agentskills.io.
- 📄 **Specification:** [Specification](https://agentskills.io/specification), agentskills.io.
- 📅 **Version:** neither page shows a date or version, so cite the section heading and the capture date.
- 🗓️ **Captured:** 2026-11-09, after reading both pages in full.
