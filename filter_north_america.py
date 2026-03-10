def keep_north_america_firms(static_df):
    static_na = static_df[static_df["Region"] == "AMER"].copy()
    static_na.reset_index(drop=True, inplace=True)
    return static_na


def extract_north_america_isin(static_na_df):
    isin_list = static_na_df["ISIN"].dropna().astype(str).unique()
    return isin_list