from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent


@dataclass(frozen=True)
class DatasetSpec:
    key: str
    filename: str
    sheet_name: str


DATASETS = (
    DatasetSpec("static", "Static_2025.xlsx", "Sheet1"),
    DatasetSpec("revenue_yearly", "DS_REV_Y_2025.xlsx", "REV"),
    DatasetSpec("co2_scope1_yearly", "DS_CO2_SCOPE_1_Y_2025.xlsx", "Scope1"),
    DatasetSpec("return_index_yearly", "DS_RI_T_USD_Y_2025.xlsx", "RI"),
    DatasetSpec("market_value_yearly", "DS_MV_T_USD_Y_2025.xlsx", "MV"),
    DatasetSpec("return_index_monthly", "DS_RI_T_USD_M_2025.xlsx", "RI"),
    DatasetSpec("market_value_monthly", "DS_MV_T_USD_M_2025.xlsx", "MV"),
    DatasetSpec("risk_free_rate", "Risk_Free_Rate_2025.xlsx", "F-F_Research_Data_Factors"),
)


def _read_excel_file(path: Path, sheet_name: str) -> pd.DataFrame:
    return pd.read_excel(path, sheet_name=sheet_name)


def _clean_panel_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.dropna(how="all").copy()

    if {"NAME", "ISIN"}.issubset(cleaned.columns):
        cleaned = cleaned[cleaned["ISIN"].notna()].copy()

    return cleaned.reset_index(drop=True)


def _clean_risk_free_rate(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.rename(columns={"Unnamed: 0": "date_code"}).copy()
    cleaned["date_code"] = pd.to_datetime(cleaned["date_code"].astype(str), format="%Y%m")
    return cleaned


def load_data() -> dict[str, pd.DataFrame]:
    data: dict[str, pd.DataFrame] = {}

    for spec in DATASETS:
        path = BASE_DIR / spec.filename
        df = _read_excel_file(path, spec.sheet_name)

        if spec.key == "risk_free_rate":
            data[spec.key] = _clean_risk_free_rate(df)
        elif spec.key == "static":
            data[spec.key] = df.dropna(how="all").reset_index(drop=True)
        else:
            data[spec.key] = _clean_panel_dataframe(df)

    return data


def load_all_data() -> dict[str, pd.DataFrame]:
    return load_data()


def build_summary(data: dict[str, pd.DataFrame]) -> pd.DataFrame:
    rows = []
    for name, df in data.items():
        rows.append(
            {
                "dataset": name,
                "rows": len(df),
                "columns": len(df.columns),
                "sample_columns": ", ".join(map(str, df.columns[:5])),
            }
        )

    return pd.DataFrame(rows).sort_values("dataset").reset_index(drop=True)
