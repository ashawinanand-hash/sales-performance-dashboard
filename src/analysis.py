"""Sales Performance Dashboard - analysis pipeline.

Reads data/sales_data.csv, computes KPIs, writes reports/kpis.json and
reports/summary.csv, and saves two charts to visualizations/.
Run from the project root:  python src/analysis.py
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "sales_data.csv"
REPORTS = ROOT / "reports"
VIZ = ROOT / "visualizations"


def main() -> None:
    REPORTS.mkdir(exist_ok=True)
    VIZ.mkdir(exist_ok=True)

    df = pd.read_csv(DATA, parse_dates=["order_date"])
    df["year_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["year"] = df["order_date"].dt.year

    total_sales = float(df["sales"].sum())
    total_profit = float(df["profit"].sum())
    total_orders = int(df["order_id"].nunique())
    by_region = df.groupby("region")["sales"].sum().sort_values(ascending=False)
    by_category = df.groupby("category")["sales"].sum().sort_values(ascending=False)
    by_product = df.groupby("product")["sales"].sum().sort_values(ascending=False)
    monthly = df.groupby("year_month")["sales"].sum()
    yearly = df.groupby("year")["sales"].sum()

    kpis = {
        "total_orders": total_orders,
        "total_sales_inr": round(total_sales, 2),
        "total_profit_inr": round(total_profit, 2),
        "profit_margin_pct": round(100 * total_profit / total_sales, 2),
        "avg_order_value_inr": round(total_sales / total_orders, 2),
        "total_quantity_sold": int(df["quantity"].sum()),
        "date_range": [str(df["order_date"].min().date()), str(df["order_date"].max().date())],
        "top_region": by_region.index[0],
        "top_region_sales_inr": round(float(by_region.iloc[0]), 2),
        "top_category": by_category.index[0],
        "top_category_sales_inr": round(float(by_category.iloc[0]), 2),
        "top_product": by_product.index[0],
        "top_product_sales_inr": round(float(by_product.iloc[0]), 2),
        "sales_by_region_inr": {k: round(float(v), 2) for k, v in by_region.items()},
        "sales_by_category_inr": {k: round(float(v), 2) for k, v in by_category.items()},
        "sales_by_year_inr": {str(k): round(float(v), 2) for k, v in yearly.items()},
        "monthly_sales_inr": {k: round(float(v), 2) for k, v in monthly.items()},
        "top_5_products_inr": {k: round(float(v), 2) for k, v in by_product.head(5).items()},
    }
    (REPORTS / "kpis.json").write_text(json.dumps(kpis, indent=2), encoding="utf-8")

    summary = (
        df.groupby(["region", "category"])
        .agg(orders=("order_id", "count"), quantity=("quantity", "sum"),
             sales_inr=("sales", "sum"), profit_inr=("profit", "sum"))
        .reset_index()
        .sort_values("sales_inr", ascending=False)
    )
    summary["profit_margin_pct"] = (100 * summary["profit_inr"] / summary["sales_inr"]).round(2)
    summary.to_csv(REPORTS / "summary.csv", index=False)

    # Chart 1: monthly sales trend
    fig, ax = plt.subplots(figsize=(12, 4.5))
    ax.plot(monthly.index, monthly.values / 1e7, color="#1F4E79", linewidth=2, marker="o", markersize=3)
    ax.fill_between(monthly.index, monthly.values / 1e7, alpha=0.12, color="#2A9D8F")
    ax.set_title("Monthly Sales Trend (2023-2025)", fontweight="bold", color="#1F4E79")
    ax.set_ylabel("Sales (₹ crore)")
    ax.tick_params(axis="x", rotation=60, labelsize=8)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(VIZ / "01_monthly_sales_trend.png", dpi=160)
    plt.close(fig)

    # Chart 2: sales by region and category
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    by_region.sort_values().plot(kind="barh", ax=axes[0], color="#1F4E79")
    axes[0].set_title("Sales by Region", fontweight="bold", color="#1F4E79")
    axes[0].set_xlabel("Sales (₹)")
    by_category.sort_values().plot(kind="barh", ax=axes[1], color="#2A9D8F")
    axes[1].set_title("Sales by Category", fontweight="bold", color="#1F4E79")
    axes[1].set_xlabel("Sales (₹)")
    for ax in axes:
        ax.grid(axis="x", alpha=0.25)
        ax.ticklabel_format(style="plain", axis="x")
    fig.tight_layout()
    fig.savefig(VIZ / "02_sales_by_region_and_category.png", dpi=160)
    plt.close(fig)

    print(f"Orders: {total_orders}  Sales: ₹{total_sales:,.2f}  Profit: ₹{total_profit:,.2f}")
    print(f"Top region: {kpis['top_region']}  Top category: {kpis['top_category']}  Top product: {kpis['top_product']}")
    print("Wrote reports/kpis.json, reports/summary.csv and 2 charts in visualizations/")


if __name__ == "__main__":
    main()
