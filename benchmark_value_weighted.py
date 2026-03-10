import pandas as pd


def get_months_for_next_year(market_value_monthly, year):
    month_cols = list(market_value_monthly.columns[2:])
    next_year = year + 1
    selected_months = [col for col in month_cols if pd.Timestamp(col).year == next_year]
    return selected_months


def build_value_weighted_weights_for_year(market_value_monthly, investment_set, year):
    isin_set = investment_set["ISIN"].astype(str).tolist()

    temp = market_value_monthly.copy()
    temp["ISIN"] = temp["ISIN"].astype(str)
    temp = temp[temp["ISIN"].isin(isin_set)].copy()

    month_cols = list(temp.columns[2:])
    dec_cols = [col for col in month_cols if pd.Timestamp(col).year == year and pd.Timestamp(col).month == 12]

    if len(dec_cols) == 0:
        raise ValueError(f"No December market cap found for year {year}")

    dec_col = dec_cols[-1]

    caps = temp[["ISIN", dec_col]].copy()
    caps.columns = ["ISIN", "market_cap"]

    caps["weight"] = caps["market_cap"] / caps["market_cap"].sum()
    caps = caps.set_index("ISIN")

    return caps["weight"]