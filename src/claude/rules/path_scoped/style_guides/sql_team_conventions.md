---
paths:
  - "**/*.sql"
---
# 🗄️ SQL Team Conventions

**Purpose:** this team's own SQL style choices. Another team can replace them with its own, while the standards stay in `sql.md`.

🧭 **Existing Projects First:** where a project already has its own clear layout, names, style or tools, follow those instead of this file and the team conventions it points to, and say so once. Use these conventions in a new or empty project, or where there's no clear pattern.

- 🔠 **Case:** UPPERCASE keywords, functions and literals, such as `SELECT`, `COALESCE` and `NULL`.
- 🏷️ **Singular Table Names:** `employee` over `employees`.
- 📋 **Leading Commas:** with one column per line, each comma starts its line:

```sql
SELECT
    employee_id
    , department_id
FROM employee
```

## 📚 Read on Demand

[`_rules_on_demand/style_guides/sql/snowflake.md`](../../on_demand/style_guides/sql/snowflake.md), in your Claude config directory, when sizing a warehouse, setting `AUTO_SUSPEND`, or when a SQLFluff rule fails.
