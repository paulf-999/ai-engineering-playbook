# Airflow AI recommendations

[Back to the backlog](README.md)

**Last reviewed:** 2026-12-23

<a id="air-01"></a>
## AIR-01: Capture task logs centrally

- **Status:** Idea
- **Value:** High
- **Effort:** High
- **Problem:** Task logs are hard to reach, especially for dbt runs through DockerOperator.
- **Recommendation:** Write task logs to Snowflake alongside the existing DAG run details. This isn't AI, but AIR-02 needs it.
- **Depends on:** Nothing.
- **First step:** Prove log capture for one dbt DAG in non-prod.
- **Done when:** Every failed task's log can be queried, with secrets removed.

<a id="air-02"></a>
## AIR-02: Add AI summaries to failure alerts

- **Status:** Idea
- **Value:** High
- **Effort:** Medium
- **Problem:** Triaging failures means reading long logs by hand.
- **Recommendation:** Add a likely cause, category and suggested fix to each failure alert. Advice only, with no automatic fixes.
- **Depends on:** AIR-01, and approval to send logs to a model.
- **First step:** Run it over 20 past failures with known causes and score the answers.
- **Done when:** Summaries are right often enough that the team relies on them for triage.

<a id="air-03"></a>
## AIR-03: Trial AI schema comparison

- **Status:** Idea
- **Value:** Medium
- **Effort:** Medium
- **Problem:** Schema changes in Airbyte sources break downstream models.
- **Recommendation:** Trial `LLMSchemaCompareOperator` from the Airflow Common AI provider package.
- **Depends on:** The provider package installed in non-prod Airflow.
- **First step:** Compare it with a plain, non-AI schema check on one feed.
- **Done when:** It catches changes that the plain check misses. Otherwise, reject it.
