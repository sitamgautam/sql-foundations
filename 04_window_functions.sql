-- ============================================
-- Window Functions in SQL
-- RANK, ROW_NUMBER, PARTITION BY
-- ============================================

-- Sample table used:
-- employees (id, name, department, salary)

-- RANK across entire table
-- Rank all employees by salary highest to lowest

SELECT 
  name,
  department,
  salary,
  RANK() OVER (ORDER BY salary DESC) AS salary_rank
FROM employees;


-- ROW_NUMBER across entire table
-- Same as RANK but no ties -- every row unique number

SELECT 
  name,
  department,
  salary,
  ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num
FROM employees;


-- RANK within each department separately
-- PARTITION BY resets the rank for each department

SELECT 
  name,
  department,
  salary,
  RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank
FROM employees;


-- Get top 1 earner from each department
-- Using window function inside CTE

WITH ranked AS (
  SELECT 
    name,
    department,
    salary,
    RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank
  FROM employees
)
SELECT name, department, salary
FROM ranked
WHERE dept_rank = 1;


-- Running total using window function
-- SUM OVER shows cumulative salary as you go down rows

SELECT 
  name,
  salary,
  SUM(salary) OVER (ORDER BY salary DESC) AS running_total
FROM employees;