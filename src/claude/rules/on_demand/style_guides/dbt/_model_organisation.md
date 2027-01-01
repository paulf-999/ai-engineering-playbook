# 🗂️ dbt Model Organisation

**Purpose:** Define the four-layer model architecture, folder structure, and the minimum requirements that every dbt model in the project must satisfy.

## 🏛️ Model Layers

The project's layers, with what each selects from and materialises as, are the team's, in [`dbt_team_conventions.md`](../../../path_scoped/style_guides/dbt_team_conventions.md).

## 📋 Contents

- [✅ Minimum requirements for dbt models](#-minimum-requirements-for-dbt-models)
- [📁 Folders](#-folders)
- [⚡ Incremental model configuration](#-incremental-model-configuration)

---

## ✅ Minimum Requirements for dbt Models

| Requirement | Detail |
|-------------|--------|
| **Surrogate key** | Staging, base and dimension models have a surrogate key, built as [`_macros_and_keys_team_conventions.md`](_macros_and_keys_team_conventions.md) sets out. An aggregate model tests its grain columns instead. |
| **dbt tests** | At minimum, apply `unique` and `not_null` tests to the surrogate key, or to an aggregate's grain columns. |
| **Source selection** | Only `staging` models select from `source()`. All downstream models use `ref()`. |
| **CTEs over subqueries** | Use CTEs — never subqueries, except in the [incremental filter](#-incremental-model-configuration). See [`../sql/_cte_style_guide.md`](../sql/_cte_style_guide.md). |
| **Row limiting** | Append the team's row-limiting macro to the final SELECT only, per [`_macros_and_keys_team_conventions.md`](_macros_and_keys_team_conventions.md), so dev and CI runs read fewer rows. |
| **Audit fields** | Staging models include the team's audit fields, per [`_macros_and_keys_team_conventions.md`](_macros_and_keys_team_conventions.md). |

---

## 📁 Folders

The project's folders, and where each layer's models and YAML go, are the team's, in [`_layout_team_conventions.md`](_layout_team_conventions.md).

---

## ⚡ Incremental Model Configuration

When a model uses `materialized='incremental'`, configure these properties explicitly — never leave them at implicit defaults:

**`unique_key`** — the column(s) that uniquely identify a row. dbt uses this to match incoming records against existing ones. Use the model's surrogate key unless the source has a reliable natural key.

**Partition Filter (`is_incremental()` Block)** — always include a filter that bounds the incremental run to a time window. Align the filter column with the table's clustering key:

```sql
{% if is_incremental() %}
  WHERE event_date >= (
      SELECT COALESCE(DATEADD('day', -3, MAX(event_date)), '1900-01-01')
      FROM {{ this }}
  )
{% endif %}
```

Count the window back from the newest loaded row, never from `CURRENT_DATE`, which silently skips rows after an outage longer than the window. The lookback (3 days above) must accommodate late-arriving data, and rows arriving later than that need a `--full-refresh`. If the source can hold wrongly future-dated rows, add `WHERE event_date <= CURRENT_DATE` after `FROM {{ this }}`, so they don't count as the newest row. Document the chosen window in a model comment if it deviates from the team default.

## 📞 Called By

This rule is invoked by [`rules/path_scoped/style_guides/dbt.md`](../../../path_scoped/style_guides/dbt.md), when adding a model or choosing its layer, prefix or materialisation.
