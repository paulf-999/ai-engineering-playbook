---
paths:
  - "**/dags/**/*.py"
---
# 🌬️ Airflow Style Guide & Standards

**Purpose:** the principles every DAG follows, so pipelines stay reliable and easy to debug. This team's layout, helpers, names and values are in [`airflow_team_conventions.md`](airflow_team_conventions.md), which loads with this guide.

## 🏗️ Core Principles

- **Idempotency:** re-running a logical date gives identical results, so dedupe inputs and use `MERGE` or `CREATE OR REPLACE`, not `INSERT`.
- **Atomicity:** one task does one logical operation, so a failure can be retried alone; group related tasks in a TaskGroup.
- **Config-Driven:** environment values such as warehouse size and Slack channels go in the DAG's config, never in DAG code.
- **Fail Fast:** inherit non-zero `retries` and a `retry_delay` from `default_args`, never set retries to `0` in production, and set `on_failure_callback`.
- **Names and Schedules:** use descriptive `snake_case` names without unclear abbreviations or acronyms, and set `schedule` explicitly, never the deprecated `schedule_interval`.

## 📚 Read on Demand

- [`_rules_on_demand/style_guides/airflow/_tasks_and_operators.md`](../../on_demand/style_guides/airflow/_tasks_and_operators.md), in your Claude config directory, when writing `dag.py`, choosing an operator or wiring tasks.
- [`_rules_on_demand/style_guides/airflow/_airflow_dag_reliability.md`](../../on_demand/style_guides/airflow/_airflow_dag_reliability.md), before changing retries, callbacks, tests or Variables.
