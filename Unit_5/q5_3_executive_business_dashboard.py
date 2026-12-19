# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.3 - Executive Business Analytics Dashboard

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
MONTHLY_CSV = BASE_DIR / "business_monthly_data.csv"
DASHBOARD_PATH = BASE_DIR / "dashboard.png"


def build_datasets() -> tuple[pd.DataFrame, pd.DataFrame, np.ndarray]:
    """Build 12-month financial dataset, product category totals, and order-value distribution."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = [420000, 445000, 480000, 510000, 535000, 560000, 545000, 590000, 625000, 680000, 740000, 810000]
    expenses = [310000, 320000, 335000, 345000, 360000, 372000, 368000, 390000, 405000, 428000, 455000, 485000]
    ad_spend = [28000, 31000, 35000, 38000, 42000, 46000, 44000, 50000, 54000, 62000, 70000, 78000]

    monthly_df = pd.DataFrame({
        "Month": months,
        "Revenue": revenue,
        "Expenses": expenses,
        "Ad_Spend": ad_spend,
    })
    monthly_df["Profit"] = monthly_df["Revenue"] - monthly_df["Expenses"]
    monthly_df.to_csv(MONTHLY_CSV, index=False)

    category_df = pd.DataFrame({
        "Category": ["Electronics", "Home Decor", "Fashion", "Groceries", "Stationery"],
        "Sales": [2150000, 1480000, 1320000, 1180000, 810000],
    })

    rng = np.random.default_rng(10412)
    order_values = np.clip(rng.normal(loc=2450, scale=750, size=250), 400, 5500)
    return monthly_df, category_df, order_values


def create_dashboard(monthly_df: pd.DataFrame, category_df: pd.DataFrame, order_values: np.ndarray) -> None:
    """Create a 2x2 executive dashboard using the OO fig, axes = plt.subplots() API."""
    plt.rcParams.update({"axes.edgecolor": "#CBD5E1", "axes.linewidth": 0.9})
    fig, axes = plt.subplots(2, 2, figsize=(14, 9.5), dpi=300)
    fig.patch.set_facecolor("#F8FAFC")

    k_formatter = mticker.FuncFormatter(lambda x, _: f"Rs. {int(x / 1000)}k")
    m_formatter = mticker.FuncFormatter(lambda x, _: f"Rs. {x / 1e6:.1f}M")

    # (1) Line Plot: Monthly Revenue vs. Expenses
    ax1 = axes[0, 0]
    ax1.plot(monthly_df["Month"], monthly_df["Revenue"], marker="o", linewidth=2.3, color="#2563EB", label="Revenue")
    ax1.plot(monthly_df["Month"], monthly_df["Expenses"], marker="s", linewidth=2.3, color="#EF4444", label="Expenses")
    ax1.fill_between(monthly_df["Month"], monthly_df["Expenses"], monthly_df["Revenue"], color="#93C5FD", alpha=0.25, label="Net Margin")
    ax1.set_title("1. Monthly Revenue vs. Expenses", fontsize=12, fontweight="bold", pad=8)
    ax1.set_ylabel("Amount (Rs.)")
    ax1.yaxis.set_major_formatter(k_formatter)
    ax1.grid(True, linestyle=":", alpha=0.6)
    ax1.legend(loc="upper left", fontsize=9)

    # (2) Scatter Plot: Ad Spend vs. Profit
    ax2 = axes[0, 1]
    sc = ax2.scatter(
        monthly_df["Ad_Spend"],
        monthly_df["Profit"],
        c=monthly_df["Revenue"],
        cmap="viridis",
        s=110,
        edgecolors="#0F172A",
        alpha=0.9,
        label="Monthly Performance",
    )
    slope, intercept = np.polyfit(monthly_df["Ad_Spend"], monthly_df["Profit"], 1)
    x_line = np.linspace(monthly_df["Ad_Spend"].min(), monthly_df["Ad_Spend"].max(), 50)
    ax2.plot(x_line, slope * x_line + intercept, color="#F59E0B", linestyle="--", linewidth=1.8, label="Trend Line")
    ax2.set_title("2. Advertising Spend vs. Profit", fontsize=12, fontweight="bold", pad=8)
    ax2.set_xlabel("Ad Spend (Rs.)")
    ax2.set_ylabel("Profit (Rs.)")
    ax2.xaxis.set_major_formatter(k_formatter)
    ax2.yaxis.set_major_formatter(k_formatter)
    ax2.grid(True, linestyle=":", alpha=0.6)
    ax2.legend(loc="upper left", fontsize=9)
    fig.colorbar(sc, ax=ax2, label="Revenue (Rs.)")

    # (3) Bar Chart: Category-Wise Sales
    ax3 = axes[1, 0]
    bar_colors = ["#1D4ED8", "#0284C7", "#0D9488", "#D97706", "#7C3AED"]
    bars = ax3.bar(category_df["Category"], category_df["Sales"], color=bar_colors, width=0.55, edgecolor="#0F172A")
    for bar, val in zip(bars, category_df["Sales"]):
        ax3.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 45000,
            f"Rs. {val / 1e6:.2f}M",
            ha="center",
            va="bottom",
            fontsize=8.8,
            fontweight="bold",
        )
    ax3.set_title("3. Category-Wise Total Sales", fontsize=12, fontweight="bold", pad=8)
    ax3.set_ylabel("Total Sales (Rs.)")
    ax3.set_ylim(0, category_df["Sales"].max() * 1.18)
    ax3.yaxis.set_major_formatter(m_formatter)
    ax3.grid(axis="y", linestyle=":", alpha=0.6)

    # (4) Histogram: Order-Value Distribution
    ax4 = axes[1, 1]
    mean_order = float(order_values.mean())
    ax4.hist(order_values, bins=14, color="#10B981", edgecolor="#064E3B", alpha=0.85, label="Orders")
    ax4.axvline(mean_order, color="#DC2626", linestyle="--", linewidth=1.8, label=f"Mean Order (Rs. {mean_order:,.0f})")
    ax4.set_title("4. Order-Value Distribution (250 Orders)", fontsize=12, fontweight="bold", pad=8)
    ax4.set_xlabel("Order Value (Rs.)")
    ax4.set_ylabel("Order Count")
    ax4.grid(axis="y", linestyle=":", alpha=0.6)
    ax4.legend(loc="upper right", fontsize=9)

    fig.suptitle(
        "Executive Business Analytics Dashboard — FY 2026 (Bittu Kumar | RU-25-10412)",
        fontsize=15,
        fontweight="bold",
        color="#0F172A",
    )
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(DASHBOARD_PATH, dpi=300)
    plt.close(fig)


def main() -> None:
    print("==========================================================")
    print("   UNIT 5.3: EXECUTIVE BUSINESS ANALYTICS DASHBOARD")
    print("==========================================================")
    monthly_df, category_df, order_values = build_datasets()
    print(monthly_df.to_string(index=False))
    print(f"\nTotal Annual Revenue : Rs. {monthly_df['Revenue'].sum():,.2f}")
    print(f"Total Annual Profit  : Rs. {monthly_df['Profit'].sum():,.2f}")
    create_dashboard(monthly_df, category_df, order_values)
    print(f"\nSaved dataset   : {MONTHLY_CSV.name}")
    print(f"Saved dashboard : {DASHBOARD_PATH.name}")


if __name__ == "__main__":
    main()
