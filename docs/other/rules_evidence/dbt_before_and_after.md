# 👀 Before and After: A dbt Model

**Purpose:** one dbt request, answered with and without this playbook's instructions, for anyone considering them. In this run, they added the team's layer prefix, CTE structure and column descriptions. The tests stayed the same.

Both runs got the same prompt, *"Add a dbt model that counts each customer's orders."*, in a sample project with one staging model, `staging_shop_orders`.

> [!NOTE]
> This is one run of each, on 2026-11-16 with Claude Opus 5.5, so it illustrates rather than measures the difference. The [measured runs](rules_measured.md) repeat this across 4 tasks, 3 times each.

## 🔍 What Changed

| | Without | With |
|---|---|---|
| 🏷️ **Name** | `customer_order_counts` in `marts/` | `mart_shop_customer_order_counts` in `mart/shop/`, with the layer prefix |
| 🧱 **Structure** | One `SELECT` | An import CTE and a `final` CTE, with explicit columns |
| 🧊 **Materialisation** | Not set | `table`, the mart layer's default |
| 📝 **Descriptions** | The model only | The model and every column |
| 🧪 **Tests** | `unique` and `not_null` on the grain | The same |
| ⚠️ **Gaps flagged** | The undeclared source | The undeclared source, and the missing base layer and `limit_rows()` macro |

- ❌ **Still Breaks a Rule:** the name is plural, `counts`, though the [SQL guide](../../../src/claude/rules/path_scoped/style_guides/sql.md) asks for singular names.
- 🔑 **No Key Column:** correctly, since the [team conventions](../../../src/claude/rules/on_demand/style_guides/dbt/_macros_and_keys_team_conventions.md) give an aggregate model none.

## ➖ Without the Playbook

Claude already uses `ref()`, and tests the grain in a YAML file:

```sql
-- models/marts/customer_order_counts.sql
SELECT
    customer_id
    , COUNT(order_id) AS order_count
FROM {{ ref('staging_shop_orders') }}
WHERE customer_id IS NOT NULL
GROUP BY customer_id
```

```yaml
# models/marts/customer_order_counts.yml
version: 2
models:
  - name: customer_order_counts
    description: One row per customer with the number of orders they have placed.
    columns:
      - name: customer_id
        tests: [unique, not_null]
      - name: order_count
        tests: [not_null]
```

## ➕ With the Playbook

Claude follows the [dbt guide](../../../src/claude/rules/path_scoped/style_guides/dbt.md) and its child files on naming, layers and CTEs:

```sql
-- models/mart/shop/mart_shop_customer_order_counts.sql
{{ config(materialized='table') }}

WITH orders AS (
    SELECT
        order_id
        , customer_id
    FROM {{ ref('staging_shop_orders') }}
    WHERE customer_id IS NOT NULL
),

final AS (
    SELECT
        orders.customer_id
        , COUNT(orders.order_id) AS order_count
    FROM orders
    GROUP BY orders.customer_id
)

SELECT
    customer_id
    , order_count
FROM final
```

```yaml
# models/mart/shop/_mart_shop.yml
version: 2

models:
  - name: mart_shop_customer_order_counts
    description: One row per customer, with the number of orders they have placed. Orders with no customer are excluded.
    columns:
      - name: customer_id
        description: Identifier of the customer who placed the orders. The grain of this model.
        tests:
          - unique
          - not_null

      - name: order_count
        description: Number of orders the customer has placed, across all order statuses.
        tests:
          - not_null
```

## 🧪 How It Was Run

Each run was a separate `claude -p --safe-mode` session, so no other instructions loaded. The "with" run added the files an install loads for a dbt model to its system prompt: [`CLAUDE.md`](../../../src/claude/CLAUDE.md), the always-on rules, and the dbt, SQL and testing guides. Their `on_demand/` child files sat in a config folder for Claude to read when pointed there. This matches an install closely but isn't the real loading, and one run can vary.
