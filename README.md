# Sales Performance Dashboard

An end-to-end data analytics project analysing retail sales performance by region, category and product, with a live interactive dashboard.

**Live Demo:** <!-- Add GitHub Pages link here after deployment -->

> **Data note:** This project uses a clearly labelled **synthetic dataset** (5,000 orders, seed 42, 2023-2025) generated for academic purposes. No real company or customer data is used, and the numbers demonstrate method and interpretation rather than real market performance.

## Problem Statement

Retail businesses often cannot see, in one place, which regions, categories and products drive revenue and profit, or how sales trend over time. This project cleans and analyses order-level sales data, computes key performance indicators (KPIs), answers business questions in SQL, and presents the results in an interactive dashboard.

## Key Performance Indicators

| KPI | Value |
|---|---|
| Total Orders | 5,000 |
| Total Sales | ₹184,346,418.97 (₹18.43 Cr) |
| Total Profit | ₹31,730,128.92 (₹3.17 Cr) |
| Profit Margin | 17.21% |
| Average Order Value | ₹36,869.28 |
| Total Quantity Sold | 11,855 |
| Top Region | West (₹48,714,005.76) |
| Top Category | Electronics (₹114,678,659.56) |
| Top Product | Laptop (₹68,774,882.62) |
| Date Range | 2023-01-01 to 2025-12-31 |

## Key Insights

- **West** is the highest-revenue region with ₹4.87 Cr in sales.
- **Electronics** dominates revenue at ₹11.47 Cr, driven mainly by Laptop sales.
- Overall profit margin is **17.21%** on ₹18.43 Cr of sales across 5,000 orders.
- Yearly sales: 2023 — ₹5.98 Cr, 2024 — ₹6.24 Cr, 2025 — ₹6.21 Cr.

## Tech Stack

- **Python** (pandas, matplotlib) — data analysis, KPI computation, charts
- **SQL** — analytical queries (`sql/queries.sql`)
- **HTML / CSS / JavaScript + Chart.js** — interactive dashboard (`index.html`), deployed on GitHub Pages

## Project Structure

```
sales-performance-dashboard/
├── index.html                  # Interactive dashboard (GitHub Pages)
├── README.md
├── requirements.txt
├── data/
│   └── sales_data.csv          # Synthetic dataset (5,000 orders)
├── src/
│   └── analysis.py             # KPI computation + charts
├── sql/
│   └── queries.sql             # Analytical SQL queries
├── reports/
│   ├── kpis.json               # Computed KPIs
│   └── summary.csv             # Region x category summary
└── visualizations/
    ├── 01_monthly_sales_trend.png
    └── 02_sales_by_region_and_category.png
```

## How to Run

```bash
pip install -r requirements.txt
python src/analysis.py
```

Then open `index.html` in a browser to view the dashboard. The script regenerates `reports/kpis.json`, `reports/summary.csv` and both charts.

## Author

Ashwin — ABES Engineering College, B.Tech 2nd Year (Data Analytics), Roll No. 2500320100337.
