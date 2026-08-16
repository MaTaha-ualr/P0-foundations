# SQL

## What It Is and Why It Matters

SQL (Structured Query Language) is the standard language for storing, manipulating, and retrieving data in relational databases. It was designed in the 1970s, standardized in the 1980s, and — unlike nearly every other technology from that era — it has not been replaced. Frameworks rise and fall, but the tables underneath them are still queried with SQL. If you learn one skill that will still be relevant in twenty years, it is this one.

The defining characteristic of SQL is that it is **declarative**: you describe *what* result you want, not *how* to compute it. Compare:

- *Imperative* (Python, Java): "Loop over every row, check if `salary > 100000`, append matching rows to a list."
- *Declarative* (SQL): "Give me the rows where `salary > 100000`."

The database's **query planner** decides how to execute your request — which indexes to use, which join order is cheapest, whether to scan or sort. This separation of intent from implementation is why SQL survived: engines got radically faster over the decades while the language stayed stable.

Why does this matter for *all three* of our audiences?

- **Data Engineers** build the pipelines that move data between systems. Those pipelines are overwhelmingly written in SQL or in tools (dbt, Spark SQL) that compile down to it.
- **AI Engineers** need training data, and training data does not live in neatly packaged CSVs — it lives in warehouses. Feature extraction, label construction, and dataset assembly are SQL jobs.
- **Data Scientists** cannot analyze what they cannot retrieve. Exploratory analysis, cohort definitions, and experiment measurement all begin with a query.

pandas and SQL solve different parts of the workflow. pandas operates on data available to a Python process, while SQL lets the database filter, join, and aggregate data close to where it is stored. Use SQL to reduce the dataset before bringing an appropriate result into Python.

## Core Concepts

### The Relational Model

A relational database organizes data into **tables** (relations). Each table has **columns** (typed attributes like `salary NUMERIC` or `hired_at DATE`) and **rows** (individual records). A **schema** defines the structure: table names, column names, data types, and constraints.

**Keys** enforce relationships and integrity:

- A **primary key** uniquely identifies each row in a table (e.g., `employee_id`). It cannot be NULL and cannot repeat.
- A **foreign key** is a column that references another table's primary key (e.g., `orders.employee_id → employees.employee_id`). The database can enforce that you cannot create an order for a nonexistent employee — this is called **referential integrity**.

### SQL Dialects

The SQL standard exists, but every engine extends it. Dialects differ in data types, date functions, and convenience syntax. The good news: roughly 90% of everyday SQL is portable.

| Engine | Type | Common in | Notable quirks |
|---|---|---|---|
| PostgreSQL | Row-oriented OLTP database | Apps, analytics, general purpose | Rich types (JSONB, arrays), standards-compliant, `ILIKE` |
| MySQL | Row-oriented OLTP database | Web apps | Backtick quoting, `LIMIT n,m` syntax, looser typing historically |
| SQLite | Embedded file database | Local dev, mobile, testing | Dynamic typing, no stored procedures, zero-config |
| BigQuery | Cloud columnar warehouse | GCP analytics | `STRUCT`/`ARRAY` types, `SAFE_CAST`, partition/cluster model |
| Snowflake | Cloud columnar warehouse | Enterprise analytics | `QUALIFY` for window filtering, semi-structured `VARIANT` |
| Redshift | Cloud columnar warehouse | AWS analytics | PostgreSQL-derived, distribution/sort keys matter |

Two terms from the table: **OLTP** (Online Transaction Processing) systems are optimized for many small reads/writes (an app inserting an order); **columnar warehouses** are optimized for scanning and aggregating huge volumes (analytics). You write nearly the same SQL against both — the engine changes, the language mostly does not.

### Logical Query Evaluation Order

SQL is *not* evaluated in the order you write it. Logically, the engine processes clauses like this:

1. `FROM` (and `JOIN`s) — assemble the working set of rows
2. `WHERE` — filter rows
3. `GROUP BY` — collapse rows into groups
4. `HAVING` — filter groups
5. `SELECT` — compute expressions, pick columns, apply `DISTINCT`
6. `ORDER BY` — sort
7. `LIMIT` / `OFFSET` — trim the result

This explains errors that confuse beginners:

```sql
SELECT department_id, AVG(salary) AS avg_salary
FROM employees
WHERE avg_salary > 90000   -- ERROR: column "avg_salary" does not exist
GROUP BY department_id;
```

`WHERE` runs *before* `SELECT`, so the alias `avg_salary` does not exist yet. The fix is `HAVING AVG(salary) > 90000` (or repeating the expression). Similarly, you can reference a `SELECT` alias in `ORDER BY` because ordering happens after selection — which feels inconsistent until you know the pipeline.

### NULL Semantics and Three-Valued Logic

`NULL` means "unknown / missing," not zero, not empty string. SQL therefore uses **three-valued logic**: every comparison is TRUE, FALSE, or UNKNOWN. Critically, `NULL = NULL` evaluates to UNKNOWN, not TRUE — an unknown value is not known to equal another unknown value.

Consequences you will hit constantly:

```sql
-- Returns ZERO rows, even if some salary IS NULL:
SELECT * FROM employees WHERE salary = NULL;     -- wrong

-- Correct:
SELECT * FROM employees WHERE salary IS NULL;    -- right
SELECT * FROM employees WHERE salary IS NOT NULL;

-- NULLs poison arithmetic and averages silently:
SELECT 10 + NULL;          -- NULL
SELECT AVG(bonus)          -- ignores NULL rows entirely (counts only non-NULL)
FROM employees;
```

Every `WHERE` filter silently drops rows where the condition evaluates to UNKNOWN. When a query returns fewer rows than expected, NULLs are suspect number one.

## Hands-On Essentials

All examples use one consistent schema. Imagine a small company analytics database:

```sql
-- One table defined in full; the other two are used throughout with
-- the columns noted in comments.

CREATE TABLE employees (
    employee_id   INTEGER PRIMARY KEY,
    first_name    VARCHAR(50)  NOT NULL,
    last_name     VARCHAR(50)  NOT NULL,
    department_id INTEGER      REFERENCES departments(department_id),
    salary        NUMERIC(10, 2),
    bonus         NUMERIC(10, 2),            -- nullable: not everyone gets one
    hired_at      DATE         NOT NULL,
    manager_id    INTEGER      REFERENCES employees(employee_id),  -- self-reference
    updated_at    TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- departments(department_id INTEGER PRIMARY KEY, name VARCHAR, location VARCHAR)
-- orders(order_id INTEGER PRIMARY KEY, employee_id INTEGER REFERENCES employees,
--        customer_name VARCHAR, amount NUMERIC, status VARCHAR,  -- 'completed','refunded','pending'
--        ordered_at TIMESTAMP)
```

### SELECT, WHERE, ORDER BY, LIMIT

```sql
-- Pick columns explicitly; filter rows; sort; cap the output.
SELECT first_name, last_name, salary
FROM employees
WHERE salary >= 80000
ORDER BY salary DESC, last_name ASC    -- tiebreak by name
LIMIT 10;                              -- top 10 earners
```

### Filtering Patterns

```sql
SELECT * FROM orders
WHERE status IN ('completed', 'pending')        -- set membership
  AND amount BETWEEN 100 AND 500                -- inclusive range
  AND customer_name LIKE 'A%'                   -- starts with 'A' (% = any run of chars)
  AND customer_name NOT LIKE '%_corp'           -- _ matches exactly one char
  AND ordered_at IS NOT NULL;                   -- never use = NULL
```

### Aggregates

Aggregate functions collapse many rows into one value.

```sql
SELECT
    COUNT(*)              AS total_rows,       -- counts ALL rows, NULLs included
    COUNT(bonus)          AS with_bonus,       -- counts only non-NULL bonus values
    COUNT(DISTINCT department_id) AS dept_count,
    SUM(amount)           AS revenue,
    AVG(amount)           AS avg_order,        -- NULL amounts are skipped
    MIN(ordered_at)       AS first_order,
    MAX(ordered_at)       AS last_order
FROM orders
WHERE status = 'completed';
```

`COUNT(*)` versus `COUNT(col)` is a classic interview and bug source: the first counts rows, the second counts non-NULL values in that column. They differ exactly when the column contains NULLs.

### GROUP BY and HAVING

```sql
-- Revenue and order count per employee, keeping only busy sellers.
SELECT
    employee_id,
    COUNT(*)       AS order_count,
    SUM(amount)    AS total_revenue
FROM orders
WHERE status = 'completed'        -- WHERE filters rows BEFORE grouping
GROUP BY employee_id
HAVING COUNT(*) >= 5              -- HAVING filters groups AFTER aggregation
ORDER BY total_revenue DESC;
```

Rule of thumb: conditions on raw columns go in `WHERE`; conditions on aggregates go in `HAVING`. Filtering early in `WHERE` is also faster — less data to group.

### JOINs

Joins combine tables by matching key columns. Think in set terms:

- **INNER JOIN**: only rows with a match in *both* tables (the intersection).
- **LEFT JOIN**: every row from the left table, plus matches from the right; NULLs where no match exists.
- **RIGHT JOIN**: mirror image of LEFT.
- **FULL OUTER JOIN**: all rows from both sides, NULLs wherever a match is missing (the union).
- **CROSS JOIN**: Cartesian product — every row paired with every row. Rarely wanted, occasionally useful (e.g., generating a date × product grid).

```sql
-- Which employees sold what?
SELECT e.first_name, e.last_name, o.order_id, o.amount
FROM employees e
INNER JOIN orders o ON o.employee_id = e.employee_id;   -- drops employees with no orders

-- ALL employees, even those with zero orders (their order columns become NULL):
SELECT e.first_name, COUNT(o.order_id) AS order_count   -- COUNT(o.order_id) yields 0, COUNT(*) would yield 1
FROM employees e
LEFT JOIN orders o
       ON o.employee_id = e.employee_id
      AND o.status = 'completed'     -- condition in ON keeps unmatched employees;
GROUP BY e.employee_id, e.first_name; -- putting it in WHERE would turn this into an INNER JOIN
```

**Fan-out warning:** joins multiply rows when the match is not one-to-one. If an employee has 3 orders and you join `orders` to a table where each order has 4 line items, the employee's salary appears 12 times. A `SUM(e.salary)` after that join is inflated 12×. Before aggregating after a join, ask: "What is the grain (one row per what) of this result?" Aggregate at the correct grain in a subquery first, then join.

### Self-Joins

A table can join to itself — essential for hierarchies stored in one table:

```sql
-- Each employee with their manager's name (LEFT keeps top-level managers).
SELECT
    e.first_name || ' ' || e.last_name AS employee,   -- || is string concatenation (Postgres/SQLite)
    m.first_name || ' ' || m.last_name AS manager
FROM employees e
LEFT JOIN employees m ON m.employee_id = e.manager_id;
```

### Subqueries and CTEs: Choose for Clarity

A **subquery** is a query nested inside another. A **CTE** (Common Table Expression, the `WITH` clause) names a query block so later blocks can reference it like a table. CTEs often make multi-stage transformations easier to read and test; a short subquery can be clearer for a single local calculation. Performance and materialization behavior vary by database and version, so confirm important queries with the query plan instead of assuming one form is faster.

```sql
-- Subquery version (hard to extend):
SELECT * FROM (
    SELECT employee_id, SUM(amount) AS rev
    FROM orders GROUP BY employee_id
) t WHERE rev > 10000;

-- CTE version (readable, composable):
WITH employee_revenue AS (
    SELECT employee_id, SUM(amount) AS rev
    FROM orders
    WHERE status = 'completed'
    GROUP BY employee_id
)
SELECT e.first_name, r.rev
FROM employee_revenue r
JOIN employees e ON e.employee_id = r.employee_id
WHERE r.rev > 10000;
```

### Window Functions

Window functions compute a value *across a set of related rows* while keeping every row in the output — no collapsing. The `OVER` clause defines the "window": `PARTITION BY` splits rows into groups, `ORDER BY` inside the window defines sequence for ranking and running calculations.

```sql
SELECT
    first_name,
    department_id,
    salary,
    -- Ranking within each department:
    ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rn,  -- 1,2,3,4 (no ties)
    RANK()       OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk, -- ties share rank, gaps after
    DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS dr,  -- ties share rank, no gaps
    -- Compare with previous row:
    LAG(salary)  OVER (PARTITION BY department_id ORDER BY hired_at) AS prev_hire_salary,
    LEAD(salary) OVER (PARTITION BY department_id ORDER BY hired_at) AS next_hire_salary,
    -- Running total:
    SUM(salary)  OVER (PARTITION BY department_id ORDER BY hired_at) AS running_payroll,
    -- Plain aggregate against the whole partition:
    AVG(salary)  OVER (PARTITION BY department_id) AS dept_avg_salary
FROM employees;
```

Ranks with two people tied at the top illustrate the difference:

| Row value | ROW_NUMBER | RANK | DENSE_RANK |
|---|---|---|---|
| 100 | 1 | 1 | 1 |
| 100 | 2 | 1 | 1 |
| 90 | 3 | 3 | 2 |
| 80 | 4 | 4 | 3 |

A canonical use case — "latest record per entity," which appears in every ETL job and feature pipeline:

```sql
WITH ranked AS (
    SELECT o.*,
           ROW_NUMBER() OVER (PARTITION BY customer_name ORDER BY ordered_at DESC) AS rn
    FROM orders o
)
SELECT * FROM ranked WHERE rn = 1;   -- most recent order per customer
```

**PARTITION BY vs GROUP BY** — the distinction everyone must internalize:

| | GROUP BY | Window `PARTITION BY` |
|---|---|---|
| Output rows | One row per group | All input rows preserved |
| Purpose | Aggregate/collapse data | Annotate rows with group-level values |
| Combine with detail columns? | No (only keys + aggregates) | Yes — row detail and aggregate side by side |
| Can filter groups? | `HAVING` | Wrap in CTE and filter on the window result |

### CASE WHEN

Conditional logic inside a query — the SQL `if/else`:

```sql
SELECT
    first_name,
    CASE
        WHEN salary >= 120000 THEN 'senior'
        WHEN salary >= 80000  THEN 'mid'
        ELSE 'junior'
    END AS level,
    -- CASE inside an aggregate = "conditional aggregation" (pivot-lite):
    COUNT(CASE WHEN status = 'refunded' THEN 1 END) AS refunds
FROM employees e
LEFT JOIN orders o ON o.employee_id = e.employee_id
GROUP BY first_name, salary;
```

### String, Date, and Utility Functions

Names vary by dialect (the examples below are PostgreSQL-flavored); the concepts are universal.

```sql
SELECT
    UPPER(first_name)                     AS shouty_name,
    LEFT(customer_name, 3)                AS cust_prefix,
    COALESCE(bonus, 0)                    AS bonus_or_zero,   -- first non-NULL argument
    CAST(salary AS INTEGER)               AS salary_int,       -- explicit type conversion
    DATE_TRUNC('month', ordered_at)       AS order_month,      -- bucket timestamps to month start
    ordered_at::date                      AS order_day,        -- Postgres cast shorthand
    ordered_at - INTERVAL '30 days'       AS thirty_days_ago
FROM employees e
JOIN orders o ON o.employee_id = e.employee_id;
-- Equivalents elsewhere: BigQuery DATE_TRUNC is the same; MySQL uses DATE_FORMAT;
-- Snowflake shares DATE_TRUNC. Always check your dialect's date functions.
```

### UNION vs UNION ALL

`UNION` stacks two result sets and **removes duplicates** (requires a sort/dedup pass); `UNION ALL` stacks them as-is. Default to `UNION ALL` — it is faster and usually what you intend. Use `UNION` only when deduplication is genuinely required.

```sql
SELECT employee_id, 'employee' AS source FROM employees
UNION ALL
SELECT employee_id, 'has_orders' AS source FROM orders;
```

### INSERT, UPDATE, DELETE

```sql
INSERT INTO departments (department_id, name, location)
VALUES (1, 'Engineering', 'Berlin');

UPDATE employees
SET salary = salary * 1.05,
    updated_at = CURRENT_TIMESTAMP
WHERE department_id = 1;          -- never UPDATE without WHERE unless you mean it

DELETE FROM orders
WHERE status = 'pending'
  AND ordered_at < CURRENT_DATE - INTERVAL '1 year';
```

Safety habit: run the `WHERE` clause as a `SELECT` first to preview affected rows, and wrap destructive changes in a transaction (`BEGIN; ... COMMIT;` or `ROLLBACK;`).

### CREATE VIEW

A **view** is a saved query that behaves like a table — it stores logic, not data (a *materialized view* does store data and must be refreshed). Views give downstream users a clean, stable interface over messy raw tables.

```sql
CREATE VIEW v_completed_orders AS
SELECT order_id, employee_id, customer_name, amount, ordered_at
FROM orders
WHERE status = 'completed';

SELECT * FROM v_completed_orders WHERE amount > 500;
```

### Indexes

An **index** is an auxiliary data structure (usually a B-tree) that lets the database find rows by the indexed column without scanning the whole table — like a book's index versus reading every page. Indexes speed up reads on filtered/joined columns but cost storage and slow down writes (every insert must also update the index).

```sql
CREATE INDEX idx_orders_employee ON orders (employee_id);
CREATE INDEX idx_orders_ordered_at ON orders (ordered_at);
```

Indexes help when: you filter or join on the column frequently, and the table is large. They do not help when: the table is tiny, the column has few distinct values (e.g., a boolean), or your `WHERE` wraps the column in a function — `WHERE DATE(ordered_at) = '2024-01-01'` defeats the index on `ordered_at`; write `WHERE ordered_at >= '2024-01-01' AND ordered_at < '2024-01-02'` instead.

### EXPLAIN Basics

`EXPLAIN` shows the planner's execution plan; `EXPLAIN ANALYZE` actually runs the query and reports real timings.

```sql
EXPLAIN ANALYZE
SELECT * FROM orders WHERE employee_id = 42;
-- Look for: "Seq Scan" on a big table (full scan — maybe add an index)
-- vs "Index Scan using idx_orders_employee" (good).
-- Also check estimated rows vs actual rows: huge gaps mean stale statistics.
```

### Anti-Patterns

```sql
-- 1. SELECT * in production: pulls unneeded columns, breaks when schema changes,
--    and is brutal in columnar warehouses where you pay per column scanned.
SELECT * FROM orders;                                   -- avoid in real code

-- 2. NOT IN with a nullable subquery: if the subquery returns ANY NULL,
--    the whole filter evaluates to UNKNOWN for every row -> zero results.
SELECT * FROM employees
WHERE employee_id NOT IN (SELECT manager_id FROM employees WHERE manager_id IS NOT NULL);
-- Safer: use NOT EXISTS, which is NULL-proof:
SELECT * FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM employees m WHERE m.manager_id = e.employee_id);

-- 3. Functions on indexed columns in WHERE (see Indexes above) kill index usage.
```

### Realistic Multi-CTE Analytics Query

Monthly revenue per department with month-over-month change — the kind of query behind a real dashboard. Note the layered CTE structure: each step is independently testable.

```sql
WITH completed_orders AS (
    -- Layer 1: clean base data at order grain
    SELECT o.employee_id, o.amount,
           DATE_TRUNC('month', o.ordered_at) AS order_month
    FROM orders o
    WHERE o.status = 'completed'
),
monthly_dept_revenue AS (
    -- Layer 2: aggregate to month x department grain
    SELECT d.name AS department,
           c.order_month,
           SUM(c.amount) AS revenue
    FROM completed_orders c
    JOIN employees e ON e.employee_id = c.employee_id
    JOIN departments d ON d.department_id = e.department_id
    GROUP BY d.name, c.order_month
),
with_change AS (
    -- Layer 3: window functions for MoM comparison
    SELECT department,
           order_month,
           revenue,
           LAG(revenue) OVER (PARTITION BY department ORDER BY order_month) AS prev_month_revenue
    FROM monthly_dept_revenue
)
SELECT department,
       order_month,
       revenue,
       ROUND(100.0 * (revenue - prev_month_revenue) / NULLIF(prev_month_revenue, 0), 1) AS mom_pct_change
       -- NULLIF prevents division by zero on a department's first month
FROM with_change
ORDER BY order_month DESC, revenue DESC;
```

## Role-Specific Applications

### For Data Engineers

SQL is a primary implementation language for data engineering, whether authored directly or managed through tools such as dbt.

**Incremental loads.** When the source and correctness requirements allow it, process changed rows instead of rebuilding the full table. A **watermark** column (usually `updated_at`) defines the boundary. Use an overlap window so equal timestamps and slightly late records are not missed, then deduplicate or upsert by a stable key:

```sql
-- PostgreSQL example: reread a one-hour overlap, then merge/upsert these rows.
SELECT *
FROM staging.orders
WHERE updated_at >= (
    SELECT COALESCE(
        MAX(updated_at) - INTERVAL '1 hour',
        TIMESTAMP '1970-01-01 00:00:00'
    )
    FROM warehouse.orders_daily
);
```

**Idempotent merges/upserts.** A pipeline is *idempotent* if rerunning it produces the same result — essential because pipelines fail and get retried. Blind `INSERT` duplicates data on retry; upserts do not:

```sql
-- PostgreSQL / SQLite: insert, or update on key conflict
INSERT INTO employees (employee_id, first_name, salary, updated_at)
VALUES (7, 'Ada', 135000, CURRENT_TIMESTAMP)
ON CONFLICT (employee_id)
DO UPDATE SET salary     = EXCLUDED.salary,
              updated_at = EXCLUDED.updated_at;

-- Snowflake / BigQuery / Redshift: MERGE
MERGE INTO employees t
USING staging_employees s ON t.employee_id = s.employee_id
WHEN MATCHED THEN UPDATE SET salary = s.salary, updated_at = s.updated_at
WHEN NOT MATCHED THEN INSERT (employee_id, first_name, salary, updated_at)
                     VALUES (s.employee_id, s.first_name, s.salary, s.updated_at);
```

**Data quality checks in SQL.** Cheap assertions that run in CI before data is published:

```sql
-- Should return 0 rows: uniqueness check
SELECT employee_id, COUNT(*) FROM employees GROUP BY employee_id HAVING COUNT(*) > 1;
-- Should return 0 rows: null check on a required column
SELECT * FROM employees WHERE department_id IS NULL;
-- Should return 0 rows: referential integrity / orphan check
SELECT o.* FROM orders o
LEFT JOIN employees e ON e.employee_id = o.employee_id
WHERE e.employee_id IS NULL;
```

### For AI Engineers

Training data is assembled with SQL; feature correctness is a SQL problem before it is a modeling problem.

**Feature extraction.** One row per training example, features as columns — exactly the grain discipline from the joins section:

```sql
-- Training set: one row per employee, features aggregated from orders
SELECT
    e.employee_id,
    e.salary,
    COUNT(o.order_id)                                    AS lifetime_orders,
    COALESCE(SUM(o.amount), 0)                           AS lifetime_revenue,
    AVG(o.amount)                                        AS avg_order_value,
    MAX(o.ordered_at)                                    AS last_order_at,
    -- time-based window feature: revenue in trailing 90 days per employee
    SUM(o.amount) FILTER (WHERE o.ordered_at >= CURRENT_DATE - INTERVAL '90 days') AS revenue_90d
    -- (MySQL lacks FILTER; use SUM(CASE WHEN ... THEN amount ELSE 0 END))
FROM employees e
LEFT JOIN orders o ON o.employee_id = e.employee_id
WHERE e.hired_at < '2024-01-01'                          -- point-in-time cutoff: no future data
GROUP BY e.employee_id, e.salary;
```

**Avoiding train/serve skew.** Skew happens when features are computed one way for training and another way at inference. Defenses: define each feature's SQL *once* (a versioned view or dbt model) and reuse it in both paths; stamp training sets with the feature-query version and snapshot date; and enforce **point-in-time correctness** — every feature must be computable using only data available before the prediction timestamp, or you have leakage.

### For Data Scientists

**Exploratory analysis** starts with shape checks: `COUNT(*)`, `MIN/MAX` on dates, `COUNT(DISTINCT ...)` on keys, and distribution queries (`GROUP BY status` counts). Five queries in SQL usually answer "is this table what I think it is?" faster than loading it anywhere.

**Cohort analysis** — grouping users by when they started, then tracking behavior over time:

```sql
-- GoogleSQL (BigQuery); date functions differ across database engines.
WITH first_purchase AS (
    SELECT customer_name, DATE_TRUNC(DATE(MIN(ordered_at)), MONTH) AS cohort_month
    FROM orders
    WHERE status = 'completed'
    GROUP BY customer_name
),
activity AS (
    SELECT f.cohort_month,
           DATE_DIFF(DATE_TRUNC(DATE(o.ordered_at), MONTH), f.cohort_month, MONTH) AS months_since,
           COUNT(DISTINCT o.customer_name) AS active_customers
    FROM first_purchase f
    JOIN orders o ON o.customer_name = f.customer_name
    WHERE o.status = 'completed'
    GROUP BY f.cohort_month, months_since
)
SELECT cohort_month, months_since, active_customers
FROM activity
ORDER BY cohort_month, months_since;
-- Pivot the result (months as columns) for the classic cohort retention triangle.
```

**Funnel analysis** — measuring conversion between sequential steps with conditional aggregation:

```sql
SELECT
    COUNT(DISTINCT user_id)                                           AS visitors,
    COUNT(DISTINCT CASE WHEN step = 'signup' THEN user_id END)        AS signups,
    COUNT(DISTINCT CASE WHEN step = 'purchase' THEN user_id END)      AS purchasers,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN step = 'purchase' THEN user_id END)
                / NULLIF(COUNT(DISTINCT user_id), 0), 1)              AS visit_to_purchase_pct
FROM events
WHERE event_date = DATE '2024-06-01';
```

**Sampling** for quick iteration:

```sql
-- PostgreSQL: the number is a percentage.
SELECT * FROM orders TABLESAMPLE SYSTEM (1);

-- GoogleSQL (BigQuery): PERCENT is required.
SELECT * FROM orders TABLESAMPLE SYSTEM (1 PERCENT);

-- Portable fallback: ORDER BY RANDOM() LIMIT 10000  (slow on huge tables -- scans & sorts)
```

**When to switch to pandas:** pull the query result into a DataFrame when Python's statistical, modeling, reshaping, or visualization libraries are the better tool. Usually push selective filtering, joining, and aggregation into the database first. If the reduced result fits comfortably in memory, hand it to pandas; if not, keep the work in the database or use a distributed engine.

## Common Pitfalls and Best Practices

1. **NULL traps.** `NULL = NULL` is not true; `NOT IN` with NULLs returns nothing; `COUNT(col)` skips NULLs; arithmetic with NULL yields NULL. Use `IS NULL`, `NOT EXISTS`, `COALESCE`, and `NULLIF` deliberately.
2. **Join fan-out double counting.** Joining one-to-many tables before aggregating inflates sums. Check result grain, aggregate first, join after. When in doubt, `COUNT(*)` before and after the join and explain any multiplication.
3. **Implicit casting.** The engine silently converts types (`'123' = 123`, timestamp vs date comparisons). This hides bugs and can disable indexes. Compare like with like; cast explicitly.
4. **SELECT \* in production.** Wastes I/O (especially columnar warehouses, which charge per column scanned), leaks schema changes into downstream code, and obscures intent. Name your columns.
5. **Functions on filtered columns.** `WHERE UPPER(email) = 'A@B.COM'` and `WHERE DATE(ordered_at) = ...` defeat indexes. Rewrite as range conditions or use a functional index.
6. **Filtering LEFT JOINs in WHERE.** A `WHERE` condition on the right table's columns silently converts your LEFT JOIN into an INNER JOIN. Put the condition in the `ON` clause.
7. **Formatting conventions.** Consistent style makes complex queries reviewable: uppercase keywords, one column per line, leading commas (easy to comment out lines), CTEs stacked top-to-bottom, meaningful aliases:

```sql
SELECT e.first_name
     , e.last_name
     , SUM(o.amount) AS revenue
FROM employees e
JOIN orders o
  ON o.employee_id = e.employee_id
WHERE o.status = 'completed'
GROUP BY e.first_name
       , e.last_name
HAVING SUM(o.amount) > 10000
ORDER BY revenue DESC;
```

## Go Deeper

- [Mode SQL Tutorial](https://mode.com/sql-tutorial/) — well-structured, analytics-focused course from basics through window functions, with a live query editor.
- [SQLBolt](https://sqlbolt.com) — interactive, bite-sized lessons ideal for absolute beginners; exercises run in the browser.
- [PostgreSQL Official Tutorial](https://www.postgresql.org/docs/current/tutorial.html) — authoritative walkthrough from the source; the reference for the dialect you will most often meet.
- [Use The Index, Luke](https://use-the-index-luke.com) — the definitive free guide to indexing and query performance across databases.
- [PostgreSQL Window Functions Documentation](https://www.postgresql.org/docs/current/tutorial-window.html) — precise, example-driven reference for `OVER`, frames, and ranking functions.
- [LeetCode Database Problems](https://leetcode.com/problemset/database/) — interview-grade SQL problems with a built-in judge; great for deliberate practice.
- [HackerRank SQL](https://www.hackerrank.com/domains/sql) — graded SQL challenges from basic SELECTs to advanced joins and aggregations.
- [SQL for Data Scientists by Renee M. P. Teate](https://www.wiley.com/en-us/SQL+for+Data+Scientists:+A+Beginner%27s+Guide+for+Building+Datasets+for+Analysis-p-9781119669364) — book focused on building analysis-ready datasets, bridging SQL and data science workflows.

## Practice Checklist

- [ ] Write a `SELECT` with `WHERE`, `ORDER BY`, and `LIMIT` against a real table, choosing columns explicitly (no `SELECT *`).
- [ ] Demonstrate the difference between `COUNT(*)`, `COUNT(col)`, and `COUNT(DISTINCT col)` on data containing NULLs.
- [ ] Use `GROUP BY` with `HAVING`, and explain why a given condition belongs in `WHERE` versus `HAVING`.
- [ ] Write INNER, LEFT, and FULL OUTER joins; predict and verify the row counts of each.
- [ ] Trigger and diagnose join fan-out (join two one-to-many tables, observe inflated `SUM`), then fix it by pre-aggregating.
- [ ] Convert a nested-subquery report into layered CTEs and compare readability.
- [ ] Use `ROW_NUMBER` to select the most recent record per entity, and `LAG` to compute a period-over-period change.
- [ ] Reproduce the `NOT IN`-with-NULLs empty-result bug and rewrite it safely with `NOT EXISTS`.
- [ ] Write an idempotent upsert (`INSERT ... ON CONFLICT` or `MERGE`) and verify rerunning it changes nothing.
- [ ] Run `EXPLAIN ANALYZE` on a slow query, identify a sequential scan, add an index, and measure the improvement.

<!-- chapter-nav:start -->
---

[← Previous: REST APIs, JSON & Secrets](07-rest-apis.md) · [Contents](../README.md) · [Next: Engineering Best Practices →](09-engineering-practices.md)
<!-- chapter-nav:end -->
