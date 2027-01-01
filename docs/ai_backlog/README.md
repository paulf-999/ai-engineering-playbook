# 💡 AI Recommendations Backlog

**Purpose:** AI ideas worth trying with common data tools, in priority order.

Each technology has its own page, which holds the detail and current status of its ideas. The problems they describe are general risks, not findings about a real system.

New to this? Start with the [AI-ready data platform](ai_ready_data_platform.md) strategy, which covers what to do first, and what to put off, before picking an idea for a tool. To let AI agents change the platform itself, see the [AI-operable data platform](ai_operable_data_platform.md).

## 🧭 Technologies

| Technology | How AI Is Mainly Used |
|---|---|
| ❄️ [Snowflake](ai_recommendations_snowflake.md) | On the data, called from SQL |
| 🧱 [dbt](ai_recommendations_dbt.md) | To build and maintain the project |
| 🌬️ [Airflow](ai_recommendations_airflow.md) | As a step in a pipeline, and to support operations |

## 🥇 Priority Order

1. [DBT-01](ai_recommendations_dbt.md#dbt-01): Install the dbt agent skills
2. [SNOW-01](ai_recommendations_snowflake.md#snow-01): Restrict AI functions to approved roles
3. [AIR-01](ai_recommendations_airflow.md#air-01): Capture task logs centrally
4. [AIR-02](ai_recommendations_airflow.md#air-02): Add AI summaries to failure alerts
5. [DBT-02](ai_recommendations_dbt.md#dbt-02): Draft missing descriptions and tests
6. [SNOW-02](ai_recommendations_snowflake.md#snow-02): Classify free text
7. [AIR-03](ai_recommendations_airflow.md#air-03): Trial AI schema comparison
8. [DBT-03](ai_recommendations_dbt.md#dbt-03): Trial the dbt MCP server
9. [SNOW-03](ai_recommendations_snowflake.md#snow-03): Mask personal data in free text

## 📐 Conventions

- ⚖️ **Value and Effort:** Low, Medium or High. Current values are initial estimates.
- 🏷️ **Status:** Idea, Approved, In Trial, Adopted or Rejected, recorded only on the technology's page.
- 🎫 **Approved Ideas:** raise a ticket and add its link to the idea's Status field.
- 🚫 **Rejected Ideas:** keep them, and record the date, idea ID, decision and reason under Decisions.
- 🆕 **New Technology:** copy the layout of an existing technology page, then add it to the Technologies table.

## 📜 Decisions

None yet.
