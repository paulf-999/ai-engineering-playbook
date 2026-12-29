# dbt AI recommendations

[Back to the backlog](README.md)

**Last reviewed:** 2026-12-23

<a id="dbt-01"></a>
## DBT-01: Install the dbt agent skills

- **Status:** Idea
- **Value:** Medium
- **Effort:** Low
- **Problem:** AI-written models don't consistently follow dbt best practice.
- **Recommendation:** Add the dbt Labs agent skills to the team's Claude Code setup.
- **Depends on:** A check for overlap or conflict with the team's existing skills and dbt standards.
- **First step:** Compare the same modelling task with and without the skills.
- **Done when:** The skills are part of the shared setup, with team standards taking precedence.

<a id="dbt-02"></a>
## DBT-02: Draft missing descriptions and tests

- **Status:** Idea
- **Value:** Medium
- **Effort:** Low
- **Problem:** Some models lack descriptions or tests.
- **Recommendation:** Use Claude Code to draft them in small pull requests, each reviewed by someone who knows the model.
- **Depends on:** DBT-01.
- **First step:** List the models with no description, or no `not_null` and `unique` tests on `KEY`.
- **Done when:** Priority models are covered and CI blocks new gaps.

<a id="dbt-03"></a>
## DBT-03: Trial the dbt MCP server

- **Status:** Idea
- **Value:** Medium
- **Effort:** Medium
- **Problem:** AI agents lack project context such as lineage and model details.
- **Recommendation:** Trial the local dbt MCP server, which gives AI agents dbt tools, in non-prod only.
- **Depends on:** DBT-01 and least-privilege Snowflake credentials.
- **First step:** Confirm which tools work with dbt Core, without the paid dbt platform.
- **Done when:** There is a clear adopt or reject decision, based on real tasks.
