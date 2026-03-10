import numpy as np
import pandas as pd


def annualized_return(monthly_returns):
    return monthly_returns.mean() * 12


def annualized_volatility(monthly_returns):
    return monthly_returns.std(ddof=1) * np.sqrt(12)


def sharpe_ratio(monthly_returns, risk_free_rate=0.0):
    ann_ret = annualized_return(monthly_returns)
    ann_vol = annualized_volatility(monthly_returns)

    if ann_vol == 0:
        return np.nan

    return (ann_ret - risk_free_rate) / ann_vol


def summary_statistics(monthly_returns, risk_free_rate=0.0):
    stats = {
        "annualized_return": annualized_return(monthly_returns),
        "annualized_volatility": annualized_volatility(monthly_returns),
        "sharpe_ratio": sharpe_ratio(monthly_returns, risk_free_rate=risk_free_rate),
        "minimum_monthly_return": monthly_returns.min(),
        "maximum_monthly_return": monthly_returns.max(),
        "cumulative_return": (1 + monthly_returns).prod() - 1,
        "n_months": len(monthly_returns),
    }

    return pd.Series(stats)


def cumulative_returns_series(monthly_returns):
    return (1 + monthly_returns).cumprod()