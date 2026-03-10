def filter_dataset_by_isin(df, isin_list, isin_column="ISIN"):
    df = df.copy()
    df[isin_column] = df[isin_column].astype(str)
    filtered_df = df[df[isin_column].isin(isin_list)].copy()
    filtered_df.reset_index(drop=True, inplace=True)
    return filtered_df


def filter_all_datasets(data, isin_list):
    filtered_data = {}

    filtered_data["co2_scope1_yearly"] = filter_dataset_by_isin(data["co2_scope1_yearly"], isin_list)
    filtered_data["market_value_monthly"] = filter_dataset_by_isin(data["market_value_monthly"], isin_list)
    filtered_data["market_value_yearly"] = filter_dataset_by_isin(data["market_value_yearly"], isin_list)
    filtered_data["return_index_monthly"] = filter_dataset_by_isin(data["return_index_monthly"], isin_list)
    filtered_data["return_index_yearly"] = filter_dataset_by_isin(data["return_index_yearly"], isin_list)
    filtered_data["revenue_yearly"] = filter_dataset_by_isin(data["revenue_yearly"], isin_list)

    return filtered_data