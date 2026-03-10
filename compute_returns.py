import pandas as pd


def compute_monthly_returns(ri_monthly):

    df = ri_monthly.copy()

    price_cols = df.columns[2:]

    prices = df[price_cols]

    returns = prices.pct_change(axis=1)

    returns.insert(0, "ISIN", df["ISIN"])
    returns.insert(0, "NAME", df["NAME"])

    return returns