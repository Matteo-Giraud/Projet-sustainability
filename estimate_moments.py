import pandas as pd
import numpy as np


def get_estimation_window_columns(returns_monthly, year, estimation_window_months=120):
    month_cols = list(returns_monthly.columns[2:])
    end_date = pd.Timestamp(f"{year}-12-31")
    eligible_months = [col for col in month_cols if pd.Timestamp(col) <= end_date]
    window_months = eligible_months[-estimation_window_months:]
    return window_months


def estimate_moments_for_year(returns_monthly, investment_set, year, estimation_window_months=120):
    window_months = get_estimation_window_columns(
        returns_monthly,
        year,
        estimation_window_months=estimation_window_months
    )

    isin_set = investment_set["ISIN"].astype(str).tolist()

    temp = returns_monthly.copy()
    temp["ISIN"] = temp["ISIN"].astype(str)
    temp = temp[temp["ISIN"].isin(isin_set)].copy()

    temp = temp.set_index("ISIN")
    returns_matrix = temp[window_months].T

    # moyenne mensuelle
    mu_hat = returns_matrix.mean(axis=0)

    # covariance mensuelle
    sigma_hat = returns_matrix.cov()

    return mu_hat, sigma_hat, returns_matrix