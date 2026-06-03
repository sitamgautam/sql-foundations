# SQL Foundations

Practice queries covering the most important SQL concepts 
for data engineering and analytics roles.

## Topics Covered

| File | Topic | Concepts |
|------|-------|----------|
| 01_joins.sql | JOINs | INNER JOIN, LEFT JOIN, JOIN with GROUP BY |
| 02_subqueries.sql | Subqueries | WHERE, FROM, SELECT, correlated subqueries |
| 03_case_when.sql | CASE WHEN | IF ELSE logic, SUM with CASE, custom sorting |
| 04_window_functions.sql | Window Functions | RANK, ROW_NUMBER, PARTITION BY, running totals |
| 05_ctes.sql | CTEs | Named steps, multiple CTEs, replacing subqueries |

## How to Run These Queries

These queries use standard SQL syntax compatible with:
- PostgreSQL
- MySQL
- SQL Server
- SQLite

To practice online with no setup:
Go to sqlzoo.net for free browser based SQL environment.
Start at SELECT basics then move to the JOIN section.

## Key Concepts Explained

**When to use LEFT JOIN vs INNER JOIN**
Use INNER JOIN when you only want rows that exist in both tables.
Use LEFT JOIN when you need all rows from the left table 
regardless of whether a match exists on the right side.
Missing data in pipelines is common -- LEFT JOIN prevents data loss.

**When to use OR vs AND across multiple columns**
AND means both conditions must be true on the same row simultaneously.
OR means either condition satisfies the filter.
When searching for the same value across two columns, always use OR.

**When to use Window Functions vs GROUP BY**
GROUP BY collapses rows into one summary row per group.
Window Functions keep every row and add the calculation alongside.
Use GROUP BY for totals. Use Window Functions to rank or compare rows.

**When to use CTEs vs Subqueries**
Both produce the same result.
CTEs are named, reusable, and readable one step at a time.
Subqueries become unreadable when nested more than two levels deep.
Always prefer CTEs for complex logic.

## Author

Sitam Gautam
Data Engineer | Deakin Masters IT | Melbourne Australia
GitHub: github.com/sitamgautam
LinkedIn: linkedin.com/in/sitamgautam