import numpy as np
import pandas as pd


def drop_fully_missing_rows(df):
    df = df.copy()
    data_cols = df.columns[2:]
    df = df.dropna(subset=data_cols, how="all")
    df.reset_index(drop=True, inplace=True)
    return df


def convert_data_columns_to_numeric(df):
    df = df.copy()
    data_cols = df.columns[2:]
    df[data_cols] = df[data_cols].apply(pd.to_numeric, errors="coerce")
    return df


def clean_low_prices(df, threshold=0.5):
    df = df.copy()
    data_cols = df.columns[2:]
    df[data_cols] = df[data_cols].where(df[data_cols] >= threshold, np.nan)
    return df


def forward_fill_annual_data(df):
    df = df.copy()
    data_cols = df.columns[2:]
    df[data_cols] = df[data_cols].ffill(axis=1)
    return df


def clean_all_filtered_data(filtered_data):
    cleaned_data = {}

    for name, df in filtered_data.items():
        temp = drop_fully_missing_rows(df)

        # Convertir toutes les colonnes de données en numérique
        # Les erreurs texte Datastream deviennent NaN
        temp = convert_data_columns_to_numeric(temp)

        # RI : prix < 0.5 => NaN
        if name in ["return_index_monthly", "return_index_yearly"]:
            temp = clean_low_prices(temp, threshold=0.5)

        # Données annuelles : forward fill
        if name in ["co2_scope1_yearly", "market_value_yearly", "revenue_yearly"]:
            temp = forward_fill_annual_data(temp)

        cleaned_data[name] = temp

    return cleaned_data