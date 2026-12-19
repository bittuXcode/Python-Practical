# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 4 - File Handling & Introduction to NumPy
# Question Number: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

from pathlib import Path
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
CSV_OUTPUT = BASE_DIR / "sales_matrix.csv"
STORES = ["North_Store", "South_Store", "East_Store", "West_Store"]


def main() -> None:
    print("==========================================================")
    print("   UNIT 4.3: NUMPY 30-DAY x 4-STORE MATRIX ANALYZER")
    print("==========================================================")

    rng = np.random.default_rng(42)

    # 1. Create a 1D NumPy array of 120 simulated sales values (Rs. 1200 - 9500)
    raw_1d = np.round(rng.uniform(1200.0, 9500.0, size=120), 2)
    sales_matrix = raw_1d.reshape(30, 4)       # (30 days, 4 stores)
    weekly_view = sales_matrix.reshape(3, 10, 4)  # (3 ten-day periods, 10 days, 4 stores)

    print(f"1D Shape           : {raw_1d.shape}")
    print(f"(30, 4) Matrix     : {sales_matrix.shape}")
    print(f"(3, 10, 4) View    : {weekly_view.shape}")

    # Save simulated dataset as CSV for reference
    header = ",".join(STORES)
    np.savetxt(CSV_OUTPUT, sales_matrix, delimiter=",", fmt="%.2f", header=header, comments="")

    # 2. Column-wise (per store) and row-wise (daily) statistics
    store_sums = sales_matrix.sum(axis=0)
    store_means = sales_matrix.mean(axis=0)
    store_stds = sales_matrix.std(axis=0)
    peak_days_per_store = sales_matrix.argmax(axis=0) + 1  # 1-based day index

    daily_totals = sales_matrix.sum(axis=1)
    best_overall_day = int(daily_totals.argmax()) + 1

    print("\n--- Store-Wise Statistics (axis=0) ---")
    for idx, store in enumerate(STORES):
        print(
            f"{store:<12} | Sum={store_sums[idx]:>10.2f} | Mean={store_means[idx]:>8.2f} | "
            f"Std={store_stds[idx]:>7.2f} | Peak Day=Day {peak_days_per_store[idx]}"
        )

    print(f"\nBest Overall Day   : Day {best_overall_day} (Total Rs. {daily_totals[best_overall_day - 1]:.2f})")

    # 3. Extract specific period/store slices
    period2_south_west = weekly_view[1, :, 1:3]  # 2nd 10-day block, South & East stores
    first_5_days_north = sales_matrix[:5, 0]
    print(f"First 5 days (North_Store): {first_5_days_north}")
    print(f"Period 2 (South & East) mean: {period2_south_west.mean():.2f}")

    # 4. Boolean indexing to isolate outliers above 90th percentile
    p90 = float(np.percentile(sales_matrix, 90))
    outliers = sales_matrix[sales_matrix > p90]
    print(f"\n90th Percentile Threshold : Rs. {p90:.2f}")
    print(f"Outlier Count (>90th pct) : {outliers.size} values -> {np.round(outliers, 2)}")

    # 5. Broadcasting: percentage share of each store per day & 18% GST simulation
    daily_share_pct = (sales_matrix / daily_totals[:, np.newaxis]) * 100.0
    tax_rates = np.array([0.18, 0.18, 0.12, 0.18])  # broadcast across 30 days
    with_tax = np.round(sales_matrix * (1.0 + tax_rates), 2)
    print(f"Day 1 Store % Shares      : {np.round(daily_share_pct[0], 2)} (sum={daily_share_pct[0].sum():.2f}%)")
    print(f"Day 1 With Store Tax      : {with_tax[0]}")

    # 6. Inject invalid values and replace them with masked column medians
    corrupted = sales_matrix.copy()
    corrupted[2, 0] = -500.0
    corrupted[10, 2] = np.nan
    corrupted[21, 3] = -1.0

    invalid_mask = np.isnan(corrupted) | (corrupted <= 0)
    cleaned = corrupted.copy()
    for col in range(cleaned.shape[1]):
        valid_col_values = cleaned[~invalid_mask[:, col], col]
        col_median = float(np.median(valid_col_values))
        cleaned[invalid_mask[:, col], col] = col_median
        print(f"Column {STORES[col]}: replaced {int(invalid_mask[:, col].sum())} invalid value(s) with median {col_median:.2f}")

    print(f"Remaining NaN/Non-Positive after repair: {int((np.isnan(cleaned) | (cleaned <= 0)).sum())}")
    print(f"Saved dataset to: {CSV_OUTPUT.name}")


if __name__ == "__main__":
    main()
