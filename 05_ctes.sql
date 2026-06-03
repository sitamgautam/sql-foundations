-- ============================================
-- CTEs -- Common Table Expressions
-- Write SQL in clean readable named steps
-- ============================================

-- Sample table used:
-- employees (id, name, department, salary)

-- Basic CTE
-- Same as subquery but with a name

WITH avg_salary AS (
  SELECT AVG(salary) AS company_avg
  FROM employees
)
SELECT 
  name,
  salary,
  company_avg
FROM employees, avg_salary
WHERE salary > company_avg;


-- Multiple CTEs chained together
-- Step 1: calculate dept averages
-- Step 2: filter only high paying departments
-- Step 3: get employees in those departments

WITH dept_avg AS (
  SELECT 
    department,
    AVG(salary) AS avg_salary
  FROM employees
  GROUP BY department
),
high_paying_depts AS (
  SELECT department
  FROM dept_avg
  WHERE avg_salary > 60000
)
SELECT 
  e.name,
  e.department,
  e.salary
FROM employees e
INNER JOIN high_paying_depts h ON e.department = h.department
ORDER BY e.salary DESC;


-- CTE replacing nested subquery
-- Find top earner per department

-- Without CTE (hard to read):
SELECT name, department, salary FROM (
  SELECT name, department, salary,
  RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
  FROM employees
) ranked
WHERE rnk = 1;

-- With CTE (clean and readable):
WITH ranked_employees AS (
  SELECT 
    name,
    department,
    salary,
    RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
  FROM employees
)
SELECT name, department, salary
FROM ranked_employees
WHERE rnk = 1
ORDER BY salary DESC;