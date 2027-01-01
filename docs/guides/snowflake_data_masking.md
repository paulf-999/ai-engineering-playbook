# 🕶️ Snowflake Data Masking

**Purpose:** a repeatable way to hide sensitive Snowflake columns from most people while approved roles can still query the real values. It's for data platform engineers setting up masking, and needs Enterprise Edition or higher.

**How It Works:** you tag sensitive columns, and attach masking policies to the tag. The stored data doesn't change. Each time someone queries a tagged column, the policy checks their role and returns either the real value or a masked one.

> [!WARNING]
> **Not Yet Run:** the SQL on this page was checked against Snowflake's docs, but nobody has run it, so test it in non-production first.

| Section | What It Covers |
|---|---|
| 🎭 [Choose How to Mask](#-choose-how-to-mask) | Null, fixed text, partial or hashed values |
| 🔐 [Set Up the Roles](#-set-up-the-roles) | Who manages masking, and who sees real values |
| 👣 [Steps](#-steps) | The SQL, from creating roles to granting access |
| ✅ [Check It Works](#-check-it-works) | How to confirm only approved roles see real values |
| ⚠️ [Watch Out For](#️-watch-out-for) | Ways a column can end up unmasked |

## 🎭 Choose How to Mask

| Method | Use It When | Example `ELSE` Value |
|---|---|---|
| 🚫 Null or fixed text | Nobody else needs the value, which is the safest default | `'***MASKED***'` or `NULL` |
| ✂️ Partial | Part of the value is useful, such as an email's domain | `'*****@' \|\| SPLIT_PART(val, '@', 2)` |
| #️⃣ Hash | People need to count or match values without seeing them | `SHA2(val)` |

The steps below use fixed text or null. To use another method, change the `ELSE` value in the text policy, which then applies to every text column with the tag. Number and date policies must return their own type, so keep those as `NULL`.

Hashing is the weakest for guessable values, such as phone numbers, since anyone can hash a list of guesses and compare.

## 🔐 Set Up the Roles

| Role | What It's For |
|---|---|
| 🛡️ `MASKING_ADMIN` | Owns the tag and policies, kept separate from the people who own the tables |
| 🔓 `PII_READER` | Sees real values, and is granted to other roles rather than to people |

## 👣 Steps

You need the `ACCOUNTADMIN`, `USERADMIN` and `SECURITYADMIN` roles. The names are examples, and the databases, table, `ADMIN_WH` and `ANALYST_WH` warehouses and both analyst roles must already exist.

1. **Create the Roles and Grants:**

   ```sql
   USE ROLE USERADMIN;
   CREATE ROLE IF NOT EXISTS MASKING_ADMIN;
   CREATE ROLE IF NOT EXISTS PII_READER;

   USE ROLE ACCOUNTADMIN;
   CREATE SCHEMA IF NOT EXISTS GOVERNANCE.MASKING;
   GRANT USAGE ON DATABASE GOVERNANCE TO ROLE MASKING_ADMIN;
   GRANT USAGE, CREATE TAG, CREATE MASKING POLICY ON SCHEMA GOVERNANCE.MASKING TO ROLE MASKING_ADMIN;
   GRANT APPLY TAG ON ACCOUNT TO ROLE MASKING_ADMIN;
   GRANT APPLY MASKING POLICY ON ACCOUNT TO ROLE MASKING_ADMIN;
   GRANT USAGE ON DATABASE ANALYTICS TO ROLE MASKING_ADMIN;
   GRANT USAGE ON SCHEMA ANALYTICS.MART TO ROLE MASKING_ADMIN;
   GRANT USAGE ON WAREHOUSE ADMIN_WH TO ROLE MASKING_ADMIN;
   GRANT ROLE MASKING_ADMIN TO ROLE SECURITYADMIN;
   ```

2. **Create One Policy per Data Type**, since a policy only protects columns of its own type:

   ```sql
   USE ROLE MASKING_ADMIN;

   CREATE MASKING POLICY IF NOT EXISTS GOVERNANCE.MASKING.PII_VARCHAR AS (val VARCHAR) RETURNS VARCHAR ->
       CASE WHEN IS_ROLE_IN_SESSION('PII_READER') THEN val ELSE '***MASKED***' END;

   CREATE MASKING POLICY IF NOT EXISTS GOVERNANCE.MASKING.PII_NUMBER AS (val NUMBER) RETURNS NUMBER ->
       CASE WHEN IS_ROLE_IN_SESSION('PII_READER') THEN val ELSE NULL END;

   CREATE MASKING POLICY IF NOT EXISTS GOVERNANCE.MASKING.PII_DATE AS (val DATE) RETURNS DATE ->
       CASE WHEN IS_ROLE_IN_SESSION('PII_READER') THEN val ELSE NULL END;
   ```

3. **Attach the Policies to a Tag.** Run the `ALTER` once only, since a tag holds one policy per data type:

   ```sql
   USE ROLE MASKING_ADMIN;
   CREATE TAG IF NOT EXISTS GOVERNANCE.MASKING.PII;

   ALTER TAG GOVERNANCE.MASKING.PII SET
       MASKING POLICY GOVERNANCE.MASKING.PII_VARCHAR
       , MASKING POLICY GOVERNANCE.MASKING.PII_NUMBER
       , MASKING POLICY GOVERNANCE.MASKING.PII_DATE;
   ```

4. **Tag Each Sensitive Column**, which masks it straight away:

   ```sql
   USE ROLE MASKING_ADMIN;
   ALTER TABLE ANALYTICS.MART.CUSTOMER MODIFY COLUMN EMAIL SET TAG GOVERNANCE.MASKING.PII = 'email';
   ```

5. **Let a Privileged Role See Real Values.** It still needs `SELECT` on the table:

   ```sql
   USE ROLE SECURITYADMIN;
   GRANT ROLE PII_READER TO ROLE FRAUD_ANALYST;
   ```

## ✅ Check It Works

Query as both kinds of role, which you need to hold and which both need access to the table and `ANALYST_WH`. Turn secondary roles off first, since a user's other roles can also unmask data:

```sql
USE SECONDARY ROLES NONE;

USE ROLE REPORTING_ANALYST;
USE WAREHOUSE ANALYST_WH;
SELECT EMAIL FROM ANALYTICS.MART.CUSTOMER LIMIT 5;  -- expect ***MASKED***

USE ROLE FRAUD_ANALYST;
USE WAREHOUSE ANALYST_WH;
SELECT EMAIL FROM ANALYTICS.MART.CUSTOMER LIMIT 5;  -- expect real values
```

Next, list who holds `PII_READER`, and repeat for each role it returns, since they see real values too:

```sql
USE ROLE SECURITYADMIN;
SHOW GRANTS OF ROLE PII_READER;
```

Then list what protects the table. Check that every column you meant to mask has a row, since a column with no policy isn't listed, and that each row's `POLICY_STATUS` is `ACTIVE`:

```sql
USE ROLE MASKING_ADMIN;
USE WAREHOUSE ADMIN_WH;
SELECT *
FROM TABLE(ANALYTICS.INFORMATION_SCHEMA.POLICY_REFERENCES(
    REF_ENTITY_NAME => 'ANALYTICS.MART.CUSTOMER'
    , REF_ENTITY_DOMAIN => 'TABLE'
));
```

## ⚠️ Watch Out For

- 🪜 **Inherited Access:** any role above `PII_READER` sees real values too, so check who inherits it before granting it.
- 🔢 **Unmatched Types:** a tagged column with no policy for its type, such as a timestamp, stays unmasked. Test any column with decimals too, since plain `NUMBER` has no decimal places.
- 🔁 **Rebuilt Tables:** add `COPY TAGS` to `CREATE OR REPLACE TABLE` to keep its column tags. A column you rename or change the type of still loses its tag, so reapply it in the same job, such as in a dbt post-hook.
  - **Access:** the job's role needs `GRANT APPLY ON TAG GOVERNANCE.MASKING.PII`, plus `USAGE` on the `GOVERNANCE` database and `MASKING` schema.
  - **Risk:** the column is unmasked until the hook runs, and a table owner with that grant can also remove the tag.
- 📋 **Copies:** a role that sees masked values also writes masked values, while one that sees real values can create an unmasked copy, so tag the new table too.
- ✏️ **Policy Changes:** use `ALTER MASKING POLICY ... SET BODY`, since rerunning `CREATE ... IF NOT EXISTS` changes nothing, and removing and re-adding a policy leaves a gap with no masking.

## 📚 Snowflake Docs

- [Column-level security](https://docs.snowflake.com/en/user-guide/security-column-intro)
- [Tag-based masking policies](https://docs.snowflake.com/en/user-guide/tag-based-masking-policies)
- [`COPY TAGS` in `CREATE TABLE`](https://docs.snowflake.com/en/sql-reference/sql/create-table)
- [`IS_ROLE_IN_SESSION`](https://docs.snowflake.com/en/sql-reference/functions/is_role_in_session)
