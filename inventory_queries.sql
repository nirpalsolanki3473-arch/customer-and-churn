-- MySQL: import daily_sales.csv and inventory_risk.csv
-- (both are made by inventory_analysis.py) as two tables

-- which store sells the most?
SELECT store_id, SUM(units) AS total_units
FROM daily_sales GROUP BY store_id ORDER BY total_units DESC;

-- which day of the week is busiest?
SELECT weekday, ROUND(SUM(units) / COUNT(DISTINCT date)) AS avg_units
FROM daily_sales GROUP BY weekday ORDER BY avg_units DESC;

-- high value items that may be out of stock
SELECT item_id, store_id, revenue, zero_days
FROM inventory_risk
WHERE abc = 'A' AND check_stock = 'Yes'
ORDER BY revenue DESC LIMIT 20;
