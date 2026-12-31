# 🔁 CTE Style Guide

**Purpose:** Establish CTE patterns and grouping conventions for dbt models and SQL queries to improve readability and maintainability.

## 🚫 Use CTEs Rather than Subqueries

- **Preferred:** CTE statements (Common Table Expressions)
- **Avoid:** subqueries in SELECT or FROM clauses
- **Why:** CTEs are more readable and maintainable — see [dbt docs: CTE vs Subquery](https://docs.getdbt.com/terms/cte#cte-vs-subquery) for details

## 🗂️ CTE Grouping Structure

Use four logical grouping layers for all CTEs:

1. **Import CTEs:** base queries referencing source tables
2. **Logical CTEs:** preparation and transforms on the import CTEs
3. **Final CTE:** join together all logical CTEs
4. **Simple SELECT:** final SELECT statement from the final CTE

## 🔖 CTE Naming

Name each CTE for its step in lowercase `snake_case`, such as `remove_duplicates`, in dbt models too, and always name the last one `final`.

## 📋 Contents

- [📥 Import CTEs](#-import-ctes)
- [🧮 Logical CTEs](#-logical-ctes)
- [🏁 Final CTE](#-final-cte)
- [🔍 Final SELECT](#-final-select)

---

## 📥 Import CTEs

Base queries that reference source tables, which keep the source system's own names:

```sql
import_orders AS (
    SELECT
        order_id
        , customer_id
        , order_date
        , total
    FROM {{ source('jaffle_shop', 'orders') }}
),

import_customers AS (
    SELECT
        customer_id
        , first_name
        , last_name
    FROM {{ source('jaffle_shop', 'customers') }}
),
```

---

## 🧮 Logical CTEs

Perform preparation and transforms on the import CTEs:

```sql
customers AS (
    SELECT
        customer_id
        , first_name || ' ' || last_name AS customer_name
    FROM import_customers
),

orders AS (
    -- perform transforms on import_orders
    SELECT
        order_id
        , customer_id
        , total
    FROM import_orders
),
```

---

## 🏁 Final CTE

Join together all logical CTEs into a single result set:

```sql
final AS (
    SELECT
        customers.customer_name
        , orders.order_id
        , orders.total
    FROM orders
    INNER JOIN customers
        ON orders.customer_id = customers.customer_id
)
```

---

## 🔍 Final SELECT

Simple SELECT from the final CTE:

```sql
SELECT
    customer_name
    , order_id
    , total
FROM final
```

## 📞 Called By

This rule is invoked by [`rules/path_scoped/style_guides/sql.md`](../../../path_scoped/style_guides/sql.md), when structuring a query or model into CTEs.
