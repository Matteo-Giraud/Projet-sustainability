import pandas as pd
import numpy as np


def get_returns_for_year(returns_monthly, year, isin_list):
    temp = returns_monthly.copy()
    temp["ISIN"] = temp["ISIN"].astype(str)
    temp = temp[temp["ISIN"].isin(isin_list)].copy()

    month_cols = list(temp.columns[2:])
    selected_months = [col for col in month_cols if pd.Timestamp(col).year == year]

    temp = temp[["ISIN"] + selected_months].copy()
    temp = temp.set_index("ISIN")

    return temp.T


def backtest_buy_and_hold_one_year(weights, returns_monthly, year):
    weights = weights.copy()
    weights.index = weights.index.astype(str)

    yearly_returns = get_returns_for_year(
        returns_monthly=returns_monthly,
        year=year,
        isin_list=weights.index.tolist()
    )

    yearly_returns = yearly_returns.reindex(columns=weights.index)

    portfolio_returns = []
    current_weights = weights.copy()

    for month in yearly_returns.index:
        r_t = yearly_returns.loc[month].fillna(0.0)

        portfolio_return = float((current_weights * r_t).sum())
        portfolio_returns.append(portfolio_return)

        denominator = 1 + portfolio_return
        if denominator != 0:
            current_weights = current_weights * (1 + r_t) / denominator

    portfolio_returns = pd.Series(portfolio_returns, index=yearly_returns.index, name=f"portfolio_{year}")

    return portfolio_returns