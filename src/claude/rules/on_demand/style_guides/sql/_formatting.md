# 🗂️ SQL Formatting Standards

**Purpose:** Establish formatting and style conventions for SQL queries and dbt models to ensure readability, consistency, and maintainability.

## 📋 Contents

- [🔠 Keywords and capitalisation](#-keywords-and-capitalisation)
- [🔖 Naming conventions](#-naming-conventions)
- [🧱 Structure](#-structure)
- [🔗 Joins](#-joins)
- [🔤 Aliases](#-aliases)
- [📐 Indentation](#-indentation)
- [📊 Ordering and aggregation](#-ordering-and-aggregation)
- [💬 Commenting](#-commenting)

---

## 🔠 Keywords and Capitalisation

- **Keywords, Functions and Literals:** one case throughout, the team's in [`sql_team_conventions.md`](../../../path_scoped/style_guides/sql_team_conventions.md)
- **Consistency:** identifier capitalisation (column names, table names) must be consistent within a statement

## 🔖 Naming Conventions

- **Format:** `snake_case` only — letters, numbers, underscores; begin with letter; don't end with underscore
  - **Case:** never `CamelCase` — harder to scan
- **No Abbreviations:** only universally understood abbreviations allowed
- **No Prefixes:** do not prefix table names with `tbl_` or other descriptors
- **Descriptive IDs:** avoid plain `id` as sole primary key — use `order_id`, `customer_id`, etc.

## 🧱 Structure

- **Use CTEs over Subqueries:** one CTE per logical step, named descriptively
- **Follow Grouping Pattern:** Import → Logical → Final → SELECT (see [`_cte_style_guide.md`](_cte_style_guide.md))
- **DRY Code:** consolidate repeated logic using CTEs and Jinja
- **No Wildcards:** use explicit column lists rather than `SELECT *` from a table, though a dbt model may end by selecting everything from its final CTE
- **One Column per Line:** in `SELECT` statements, with commas placed as the team's conventions set

## 🔗 Joins

- **Explicit Type:** always specify `INNER JOIN`, `LEFT JOIN` — never bare `JOIN`
- **ON Placement:** place join conditions on a new indented line
- **Always Alias:** meaningful aliases, never single letters
- **Prefix Columns:** in joins with multiple tables, always prefix column names with table alias
  - **Prefer LEFT:** use `LEFT JOIN` over `RIGHT JOIN` — swap `FROM` and `JOIN` tables if needed
- **Use UNION ALL:** prefer `UNION ALL` over `UNION` unless duplicate elimination is required

## 🔤 Aliases

- **Use AS:** explicitly when aliasing columns or tables
- **Meaningful Names:** aliases should describe what the column or table represents

## 📐 Indentation

- **Spacing:** 4 spaces per indent level
- **Joins:** indented relative to `FROM` clause
- **ON Conditions:** indented relative to their `JOIN` statement

## 📊 Ordering and Aggregation

- **Select Order:** list plain fields before aggregates and window functions
- **Early Aggregation:** aggregate before joining to another table where feasible
- **Positional References:** prefer `GROUP BY 1, 2` to repeating column names
- **Limit Columns:** avoid grouping by many columns — if needed, reconsider model design

## 💬 Commenting

- **When:** include comments where logic is non-obvious
- **Block Comments:** use `/* ... */` for multi-line or statement-level comments
- **Inline Comments:** use `--` for brief explanations

```sql
SELECT file_hash  -- inline comment here
FROM file_system
WHERE file_name = '.abc';
```

```sql
/* Updating the file record after writing to the file */
UPDATE file_system
SET file_modified_date = '1980-02-22 13:19:01.00000'
    , file_size = 209732
WHERE file_name = '.abc';
```

## 📞 Called By

This rule is invoked by [`rules/path_scoped/style_guides/sql.md`](../../../path_scoped/style_guides/sql.md), before writing or reformatting a query.
