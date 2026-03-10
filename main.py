import pandas as pd

from load_data import load_all_data
from filter_north_america import keep_north_america_firms, extract_north_america_isin
from filter_all_datasets_by_isin import filter_all_datasets
from clean_data import clean_all_filtered_data
from compute_returns import compute_monthly_returns
from run_full_backtest import run_backtest
from performance_metrics import summary_statistics, cumulative_returns_series


def main():
    # =========================================================
    # 1. LOAD AND PREPARE DATA
    # =========================================================
    data = load_all_data()

    static_na = keep_north_america_firms(data["static"])
    isin_na = extract_north_america_isin(static_na)

    filtered_data = filter_all_datasets(data, isin_na)
    cleaned_data = clean_all_filtered_data(filtered_data)
    returns_monthly = compute_monthly_returns(cleaned_data["return_index_monthly"])

    # =========================================================
    # 2. RUN FULL PART I BACKTEST
    # Allocations from end-2013 to end-2024
    # Performances from 2014 to 2025
    # =========================================================
    mv_all_returns, vw_all_returns = run_backtest(
        returns_monthly=returns_monthly,
        market_value_monthly=cleaned_data["market_value_monthly"],
        co2_scope1_yearly=cleaned_data["co2_scope1_yearly"],
        start_year=2013,
        end_year=2024
    )

    # =========================================================
    # 3. COMPUTE SUMMARY STATISTICS
    # =========================================================
    mv_stats = summary_statistics(mv_all_returns)
    vw_stats = summary_statistics(vw_all_returns)

    summary_table = pd.DataFrame({
        "Minimum Variance Portfolio": mv_stats,
        "Value-Weighted Portfolio": vw_stats
    })

    returns_table = pd.DataFrame({
        "Minimum Variance": mv_all_returns,
        "Value-Weighted": vw_all_returns
    })

    mv_cumulative = cumulative_returns_series(mv_all_returns)
    vw_cumulative = cumulative_returns_series(vw_all_returns)

    cumulative_table = pd.DataFrame({
        "Minimum Variance": mv_cumulative,
        "Value-Weighted": vw_cumulative
    })

    # =========================================================
    # 4. DISPLAY RESULTS REQUIRED FOR PART I
    # =========================================================
    print("\n" + "=" * 70)
    print("PART I RESULTS - STANDARD PORTFOLIO ALLOCATION")
    print("=" * 70)

    print(f"\nNumber of North America firms in Static: {len(static_na)}")
    print(f"Number of monthly return observations (2014-2025): {len(returns_table)}")

    print("\n" + "-" * 70)
    print("SUMMARY STATISTICS REQUIRED FOR PART I")
    print("-" * 70)
    print(summary_table.round(6).to_string())

    print("\n" + "-" * 70)
    print("MONTHLY RETURNS REQUIRED FOR PART I (2014-2025)")
    print("-" * 70)
    print("\nFirst 12 monthly returns:")
    print(returns_table.head(12).round(6).to_string())

    print("\nLast 12 monthly returns:")
    print(returns_table.tail(12).round(6).to_string())

    # =========================================================
    # 5. EXTRA CHECKS TO COMPARE WITH CLASSMATES
    # =========================================================
    print("\n" + "-" * 70)
    print("EXTRA CHECKS / COMPARISON INFO")
    print("-" * 70)

    print("\nTotal cumulative return over 2014-2025:")
    print(f"Minimum Variance Portfolio : {((1 + mv_all_returns).prod() - 1):.6f}")
    print(f"Value-Weighted Portfolio   : {((1 + vw_all_returns).prod() - 1):.6f}")

    print("\nFirst 5 cumulative wealth observations:")
    print(cumulative_table.head().round(6).to_string())

    print("\nLast 5 cumulative wealth observations:")
    print(cumulative_table.tail().round(6).to_string())

    print("\nMean monthly returns:")
    print(returns_table.mean().round(6).to_string())

    print("\nMonthly return standard deviations:")
    print(returns_table.std().round(6).to_string())

    print("\nMinimum monthly returns:")
    print(returns_table.min().round(6).to_string())

    print("\nMaximum monthly returns:")
    print(returns_table.max().round(6).to_string())

    # =========================================================
    # 6. SAVE OUTPUT FILES
    # =========================================================
    summary_table.to_csv("part1_summary_statistics.csv")
    returns_table.to_csv("part1_monthly_returns_2014_2025.csv")
    cumulative_table.to_csv("part1_cumulative_returns.csv")

    print("\n" + "-" * 70)
    print("FILES SAVED")
    print("-" * 70)
    print("part1_summary_statistics.csv")
    print("part1_monthly_returns_2014_2025.csv")
    print("part1_cumulative_returns.csv")

    print("\nMain pipeline executed successfully.")


if __name__ == "__main__":
    main()