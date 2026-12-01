# ⚙️ Tasks, Operators & Dependencies

**Purpose:** how to design tasks, choose operators and wire dependencies, so DAGs stay consistent and maintainable.

## 📋 dag.py

Keep `dag.py` to the DAG definition and task wiring, with configuration read from outside the file. This team's boilerplate and helpers are in [`airflow_team_conventions.md`](../../../path_scoped/style_guides/airflow_team_conventions.md).

## 📋 Contents

- [🧩 Task design principles](#-task-design-principles)
- [🔧 Operator selection](#-operator-selection)
- [📂 DAG-specific helpers](#-dag-specific-helpers)
- [🔗 Task dependencies](#-task-dependencies)
- [📦 TaskGroups](#-taskgroups)
- [📤 XComs](#-xcoms)

---

## 🧩 Task Design Principles

- **One Operation per Task:** do not bundle unrelated steps into a single task
- **Independently Re-runnable:** tasks must be safe to rerun without side effects from previous runs
- **Simplicity:** keep task functions small and single-purpose — extract complex logic into the team's shared modules
- **Descriptive IDs:** task IDs must be unique and describe the action performed, with the team's prefixes

---

## 🔧 Operator Selection

Prefer purpose-built operators over generic ones. Common patterns:

| Use case | Preferred operator | Example |
|----------|-------------------|---------|
| Python logic | `PythonOperator` with a callable from the DAG's helpers | `task_transform()` |
| Snowflake SQL | `SQLExecuteQueryOperator`, which replaces the deprecated `SnowflakeOperator` | `task_load()` |
| dbt runs and Airbyte syncs | The team's shared helpers | `task_dbt_run()` |
| Trigger child DAG | `TriggerDagRunOperator` | `task_trigger_child()` |
| Wait for condition | A sensor, such as `ExternalTaskSensor`, with `mode="reschedule"` | avoid holding worker slots |
| Branching | `BranchPythonOperator` | conditional task routing |

---

## 📂 DAG-Specific Helpers

Keep Python callables and SQL queries out of `dag.py`, in the DAG's own helper files, as the team's conventions name them.

---

## 🔗 Task Dependencies

- **Use `>>`:** always use the `>>` operator to define dependencies
- **Never Use:** `set_upstream()` or `set_downstream()`
- **Group at Bottom:** define all dependencies together at the bottom of the DAG block, kept separate from task definitions

---

## 📦 TaskGroups

Use `TaskGroup` to visually group related tasks in the Airflow UI, and reuse the team's TaskGroup generators for common patterns.

---

## 📤 XComs

- **Use Sparingly:** XComs are not designed for large data transfers — pass only small values (IDs, counts, status flags)
- **Avoid Large Data:** do not pass DataFrames or large result sets between tasks
- **Use Storage:** write intermediate data to storage (S3, Snowflake stage) and pass only the reference

## 📞 Called By

This rule is invoked by [`rules/path_scoped/style_guides/airflow.md`](../../../path_scoped/style_guides/airflow.md), when writing `dag.py`, choosing an operator or wiring tasks.
