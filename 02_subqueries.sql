-- ============================================
-- Subqueries in SQL
-- ============================================

-- Sample table used:
-- employees (id, name, department, salary)

-- Subquery in WHERE
-- Find employees earning above company average salary

SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);


-- Subquery in FROM
-- Treat a query result as a table
-- Find departments where average salary is above 50000

SELECT department, avg_salary
FROM (
  SELECT 
    department, 
    AVG(salary) AS avg_salary
  FROM employees
  GROUP BY department
) AS dept_averages
WHERE avg_salary > 50000;


-- Subquery in SELECT
-- Show each employee salary vs company average

SELECT 
  name,
  salary,
  (SELECT AVG(salary) FROM employees) AS company_avg,
  salary - (SELECT AVG(salary) FROM employees) AS diff_from_avg
FROM employees
ORDER BY diff_from_avg DESC;


-- Correlated subquery
-- Find the highest paid employee in each department

SELECT name, department, salary
FROM employees e1
WHERE salary = (
  SELECT MAX(salary) 
  FROM employees e2 
  WHERE e2.department = e1.department
);