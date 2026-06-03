-- ============================================
-- JOINs in SQL
-- INNER JOIN vs LEFT JOIN
-- ============================================

-- Sample tables used in these examples:
-- customers (id, name, city)
-- orders (id, customer_id, amount, product)

-- INNER JOIN
-- Returns only customers who have placed an order
-- Customers with no orders are excluded

SELECT 
  customers.name,
  orders.amount,
  orders.product
FROM customers
INNER JOIN orders ON customers.id = orders.customer_id;


-- LEFT JOIN
-- Returns ALL customers
-- Customers with no orders show NULL in order columns

SELECT 
  customers.name,
  orders.amount,
  orders.product
FROM customers
LEFT JOIN orders ON customers.id = orders.customer_id;


-- LEFT JOIN with filter
-- Find customers who have NEVER placed an order

SELECT 
  customers.name
FROM customers
LEFT JOIN orders ON customers.id = orders.customer_id
WHERE orders.customer_id IS NULL;


-- JOIN with GROUP BY
-- Total amount spent by each customer

SELECT 
  customers.name,
  SUM(orders.amount) AS total_spent
FROM customers
LEFT JOIN orders ON customers.id = orders.customer_id
GROUP BY customers.name
ORDER BY total_spent DESC;