# 🌬️ Airflow AI Recommendations

**Purpose:** three ideas for using AI with Airflow, for data engineers choosing what to try.

**Last Reviewed:** 2026-12-23

The [backlog page](README.md) gives the priority order and possible statuses.

| Idea | Value/Effort | Status |
|---|---|---|
| 📥 [Central Task Logs](#air-01) | High/High | Idea |
| 🚨 [AI Summaries in Failure Alerts](#air-02) | High/Medium | Idea |
| 🧬 [Trial AI Schema Comparison](#air-03) | Medium/Medium | Idea |

<a id="air-01"></a>

## 📥 AIR-01: Capture Task Logs Centrally

- ❓ **Problem:** Task logs can be hard to reach, especially when a task runs in a container, such as dbt through `DockerOperator`.
- 💡 **Recommendation:** Store task logs centrally, linked to DAG run details, in Snowflake or through remote logging. This isn't AI, but AIR-02 needs it.
- 👣 **First Step:** Compare storing logs in Snowflake with Airflow's built-in remote logging, then prove log capture for one dbt DAG in non-prod. It depends on nothing else.
- ✅ **Done When:** Every failed task's log can be queried, with secrets removed.

<a id="air-02"></a>

## 🚨 AIR-02: Add AI Summaries to Failure Alerts

- ❓ **Problem:** Triaging a failure can mean reading long logs by hand.
- 💡 **Recommendation:** Add a likely cause, category and suggested fix to each failure alert. This is advice only, with no automatic fixes.
- 👣 **First Step:** Run it over 20 past failures with known causes and score the answers. It depends on AIR-01, and approval to send logs to a model.
- ✅ **Done When:** Summaries are right often enough that the team relies on them for triage.

<a id="air-03"></a>

## 🧬 AIR-03: Trial AI Schema Comparison

- ❓ **Problem:** Schema changes in source data, such as feeds loaded by Airbyte, can break downstream models.
- 💡 **Recommendation:** Trial `LLMSchemaCompareOperator` from the Airflow Common AI provider package.
- 👣 **First Step:** Compare it with a plain, non-AI schema check on one feed. It depends on the provider package being installed in non-prod Airflow.
- ✅ **Done When:** It catches changes that the plain check misses. Otherwise, reject it.
