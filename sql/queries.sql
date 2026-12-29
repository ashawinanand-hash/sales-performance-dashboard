-- Sales Performance Dashboard: analytical SQL queries
-- Table: sales_data(order_id, order_date, region, category, product, quantity, sales, profit)

-- Q1: Total sales, profit and orders by region
SELECT region,
       COUNT(*) AS total_orders,
       ROUND(SUM(sales), 2) AS total_sales,
       ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY region
ORDER BY total_sales DESC;

-- Q2: Sales and profit margin by category
SELECT category,
       COUNT(*) AS total_orders,
       ROUND(SUM(sales), 2) AS total_sales,
       ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS profit_margin_pct
FROM sales_data
GROUP BY category
ORDER BY total_sales DESC;

-- Q3: Monthly sales trend with running total (window function)
SELECT strftime('%Y-%m', order_date) AS year_month,
       ROUND(SUM(sales), 2) AS monthly_sales,
       ROUND(SUM(SUM(sales)) OVER (ORDER BY strftime('%Y-%m', order_date)), 2) AS running_total
FROM sales_data
GROUP BY year_month
ORDER BY year_month;

-- Q4: Top 5 products by revenue using RANK()
SELECT product, category, total_sales, sales_rank
FROM (
    SELECT product, category,
           ROUND(SUM(sales), 2) AS total_sales,
           RANK() OVER (ORDER BY SUM(sales) DESC) AS sales_rank
    FROM sales_data
    GROUP BY product, category
)
WHERE sales_rank <= 5
ORDER BY sales_rank;

-- Q5: Average order value and quantity by region and category
SELECT region, category,
       COUNT(*) AS orders,
       ROUND(AVG(sales), 2) AS avg_order_value,
       SUM(quantity) AS total_quantity
FROM sales_data
GROUP BY region, category
ORDER BY region, avg_order_value DESC;

-- Q6: Year-over-year sales growth
SELECT CAST(strftime('%Y', order_date) AS INTEGER) AS sales_year,
       ROUND(SUM(sales), 2) AS total_sales,
       ROUND(100.0 * (SUM(sales) - LAG(SUM(sales)) OVER (ORDER BY strftime('%Y', order_date)))
             / LAG(SUM(sales)) OVER (ORDER BY strftime('%Y', order_date)), 2) AS yoy_growth_pct
FROM sales_data
GROUP BY sales_year
ORDER BY sales_year;
