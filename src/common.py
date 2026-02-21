from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple

import pandas as pd


TARGET_COL = "stroke"


@dataclass(frozen=True)
class StrokeColumns:
    numeric: List[str]
    categorical: List[str]


def infer_columns(df: pd.DataFrame) -> StrokeColumns:
    cols = [c for c in df.columns if c != TARGET_COL]

    numeric = []
    categorical = []
    for c in cols:
        if pd.api.types.is_numeric_dtype(df[c]):
            numeric.append(c)
        else:
            categorical.append(c)

    return StrokeColumns(numeric=numeric, categorical=categorical)


def load_dataset(path: str) -> Tuple[pd.DataFrame, pd.Series]:
    df = pd.read_csv(path)

    if TARGET_COL not in df.columns:
        raise ValueError(f"Не найдена колонка '{TARGET_COL}'.")

    y = df[TARGET_COL].astype(int)
    x = df.drop(columns=[TARGET_COL])

    if "id" in x.columns:
        x = x.drop(columns=["id"])

    return x, y