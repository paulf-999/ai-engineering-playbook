# AI recommendations backlog

AI ideas worth recommending, grouped by technology. This parent page holds the priorities, conventions and decisions. Each child page holds the detail and current status of its own ideas.

## Technologies

| Technology | Page | How AI is mainly used |
|---|---|---|
| Snowflake | [ai_recommendations_snowflake.md](ai_recommendations_snowflake.md) | On the data, called from SQL |
| dbt | [ai_recommendations_dbt.md](ai_recommendations_dbt.md) | To build and maintain the project |
| Airflow | [ai_recommendations_airflow.md](ai_recommendations_airflow.md) | As a step in a pipeline, and to support operations |

## Priority order

1. [DBT-01](ai_recommendations_dbt.md#dbt-01): Install the dbt agent skills
2. [SNOW-01](ai_recommendations_snowflake.md#snow-01): Restrict AI functions to approved roles
3. [AIR-01](ai_recommendations_airflow.md#air-01): Capture task logs centrally
4. [AIR-02](ai_recommendations_airflow.md#air-02): Add AI summaries to failure alerts
5. [DBT-02](ai_recommendations_dbt.md#dbt-02): Draft missing descriptions and tests
6. [SNOW-02](ai_recommendations_snowflake.md#snow-02): Classify free text
7. [AIR-03](ai_recommendations_airflow.md#air-03): Trial AI schema comparison
8. [DBT-03](ai_recommendations_dbt.md#dbt-03): Trial the dbt MCP server
9. [SNOW-03](ai_recommendations_snowflake.md#snow-03): Mask personal data in free text

## Conventions

- **Value and effort:** Low, Medium or High. Current values are initial estimates.
- **Status:** Idea, Approved, In trial, Adopted or Rejected. Recorded on the child page only.
- **Approved ideas:** Raise a ticket and add its link to the idea's Status field.
- **Rejected ideas:** Keep them, and record the reason under Decisions.
- **New technology:** Copy the layout of an existing child page, then add it to the Technologies table.

## Decisions

| Date | ID | Decision | Reason |
|---|---|---|---|
