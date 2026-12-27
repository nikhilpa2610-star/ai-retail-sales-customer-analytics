-- Retail analytics SQL (SQLite / standard SQL). Load data/retail_orders.csv as table retail_orders.
-- 1) Monthly revenue trend
SELECT strftime('%Y-%m',order_date) AS month, COUNT(*) orders, ROUND(SUM(revenue),2) revenue, ROUND(AVG(revenue),2) aov
FROM retail_orders GROUP BY month ORDER BY month;
-- 2) Top categories & cities
SELECT category, ROUND(SUM(revenue),2) revenue, ROUND(SUM(profit),2) profit FROM retail_orders GROUP BY category ORDER BY revenue DESC;
SELECT city, region, COUNT(*) orders, ROUND(SUM(revenue),2) revenue FROM retail_orders GROUP BY city,region ORDER BY revenue DESC LIMIT 10;
-- 3) Channel performance and return rate
SELECT channel, COUNT(*) orders, ROUND(SUM(revenue),2) revenue, ROUND(AVG(returned)*100,2) return_rate_pct FROM retail_orders GROUP BY channel;
-- 4) Repeat customers (frequency >= 5) share of revenue
WITH cust AS (SELECT customer_id, COUNT(*) freq, SUM(revenue) spend FROM retail_orders GROUP BY customer_id)
SELECT CASE WHEN freq>=5 THEN 'Repeat (5+)' ELSE 'Occasional (<5)' END grp, COUNT(*) customers, ROUND(SUM(spend),2) revenue FROM cust GROUP BY grp;
-- 5) Discount impact
SELECT discount, COUNT(*) orders, ROUND(AVG(revenue),2) aov, ROUND(AVG(profit),2) avg_profit FROM retail_orders GROUP BY discount ORDER BY discount;
