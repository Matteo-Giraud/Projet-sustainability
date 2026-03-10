import pandas as pd
import numpy as np


def get_month_columns(df):
    return list(df.columns[2:])


def count_valid_returns(row, month_cols):
    return row[month_cols].notna().sum()


def compute_zero_return_ratio(row, month_cols):
    valid_returns = row[month_cols].dropna()

    if len(valid_returns) == 0:
        return np.nan

    return (valid_returns == 0).mean()


def find_year_column(df, year):
    if year in df.columns:
        return year
    if str(year) in df.columns:
        return str(year)
    raise KeyError(f"Year column {year} not found in dataframe columns")


def build_investment_set_for_year(
    returns_monthly,
    co2_scope1_yearly,
    year,
    min_return_obs=36,
    stale_price_threshold=0.50,
    estimation_window_months=120
):
    month_cols = get_month_columns(returns_monthly)

    end_date = pd.Timestamp(f"{year}-12-31")
    eligible_months = [col for col in month_cols if pd.Timestamp(col) <= end_date]

    window_months = eligible_months[-estimation_window_months:]

    temp = returns_monthly[["NAME", "ISIN"] + window_months].copy()

    temp["n_valid_returns"] = temp.apply(
        lambda row: count_valid_returns(row, window_months), axis=1
    )

    temp["zero_return_ratio"] = temp.apply(
        lambda row: compute_zero_return_ratio(row, window_months), axis=1
    )

    year_col = find_year_column(co2_scope1_yearly, year)

    co2_check = co2_scope1_yearly[["ISIN", year_col]].copy()
    co2_check.columns = ["ISIN", "co2_available"]

    temp = temp.merge(co2_check, on="ISIN", how="left")

    investment_set = temp[
        (temp["n_valid_returns"] >= min_return_obs) &
        (temp["zero_return_ratio"] <= stale_price_threshold) &
        (temp["co2_available"].notna())
    ].copy()

    investment_set.reset_index(drop=True, inplace=True)

    return investment_set