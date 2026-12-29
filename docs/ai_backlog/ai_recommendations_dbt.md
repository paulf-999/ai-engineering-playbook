# 🧱 dbt AI Recommendations

**Purpose:** ideas for using AI with dbt, a tool that builds data models from SQL.

**Last Reviewed:** 2026-12-23

Here, AI mainly helps to write and maintain the dbt project. The [backlog page](README.md) sets the priority order and lists the statuses an idea can have.

<a id="dbt-01"></a>

## 🧰 DBT-01: Install the dbt Agent Skills

- 🏷️ **Status:** Idea, with medium value and low effort.
- ❓ **Problem:** AI-written models may not consistently follow dbt best practice.
- 💡 **Recommendation:** Add the dbt Labs agent skills, which are instructions an AI tool loads for dbt work, to the team's Claude Code setup.
- 👣 **First Step:** Compare the same modelling task with and without the skills. It depends on a check for overlap or conflict with the team's existing skills and dbt standards.
- ✅ **Done When:** The skills are part of the shared setup, with team standards taking precedence.

<a id="dbt-02"></a>

## 📝 DBT-02: Draft Missing Descriptions and Tests

- 🏷️ **Status:** Idea, with medium value and low effort.
- ❓ **Problem:** Models can lack descriptions or tests, as dbt requires neither by default.
- 💡 **Recommendation:** Use Claude Code to draft them in small pull requests, each reviewed by someone who knows the model.
- 👣 **First Step:** List the models with no description, or no `not_null` and `unique` tests on their key column. It depends on DBT-01.
- ✅ **Done When:** Priority models are covered and CI blocks new gaps.

<a id="dbt-03"></a>

## 🔌 DBT-03: Trial the dbt MCP Server

- 🏷️ **Status:** Idea, with medium value and medium effort.
- ❓ **Problem:** AI agents can lack project context, such as lineage and model details.
- 💡 **Recommendation:** Trial the local dbt MCP (Model Context Protocol) server, which gives AI agents dbt tools, in non-prod only.
- 👣 **First Step:** Confirm which tools work with dbt Core, without the paid dbt platform. It depends on DBT-01 and least-privilege Snowflake credentials.
- ✅ **Done When:** There is a clear adopt or reject decision, based on real tasks.
