-- ============================================
-- CASE WHEN in SQL
-- IF ELSE logic inside queries
-- ============================================

-- Sample table used:
-- employees (id, name, department, salary)

-- Basic CASE WHEN
-- Label employees by salary level

SELECT 
  name,
  salary,
  CASE 
    WHEN salary < 50000 THEN 'Junior'
    WHEN salary BETWEEN 50000 AND 80000 THEN 'Mid'
    WHEN salary > 80000 THEN 'Senior'
    ELSE 'Unknown'
  END AS level
FROM employees;


-- CASE WHEN inside SUM
-- Count how many employees are in each level

SELECT
  SUM(CASE WHEN salary < 50000 THEN 1 ELSE 0 END) AS junior_count,
  SUM(CASE WHEN salary BETWEEN 50000 AND 80000 THEN 1 ELSE 0 END) AS mid_count,
  SUM(CASE WHEN salary > 80000 THEN 1 ELSE 0 END) AS senior_count
FROM employees;


-- CASE WHEN with GROUP BY
-- Count employees per level per department

SELECT
  department,
  SUM(CASE WHEN salary < 50000 THEN 1 ELSE 0 END) AS junior_count,
  SUM(CASE WHEN salary BETWEEN 50000 AND 80000 THEN 1 ELSE 0 END) AS mid_count,
  SUM(CASE WHEN salary > 80000 THEN 1 ELSE 0 END) AS senior_count
FROM employees
GROUP BY department
ORDER BY department;


-- CASE WHEN for custom sorting
-- Sort departments in specific order not alphabetical

SELECT name, department, salary
FROM employees
ORDER BY 
  CASE department
    WHEN 'Engineering' THEN 1
    WHEN 'Sales' THEN 2
    WHEN 'HR' THEN 3
    ELSE 4
  END;