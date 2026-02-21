from __future__ import annotations

import argparse
from pathlib import Path

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .common import infer_columns, load_dataset

def build_pipeline(numeric_cols: list[str], categorical_cols: list[str]) -> Pipeline:
    numeric_pipe = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipe = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_pipe, numeric_cols),
            ("cat", categorical_pipe, categorical_cols),
        ],
        remainder="drop",
    )

    clf = MLPClassifier(
        hidden_layer_sizes=(64, 32),
        activation="relu",
        solver="adam",
        alpha=1e-4,
        batch_size=128,
        learning_rate_init=1e-3,
        max_iter=300,
        random_state=42,
        early_stopping=True,
        n_iter_no_change=15,
        verbose=True,
    )

    return Pipeline(steps=[("prep", preprocessor), ("model", clf)])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    x, y = load_dataset(args.data)
    cols = infer_columns(x)

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42, stratify=y
    )

    pipe = build_pipeline(cols.numeric, cols.categorical)

    pipe.fit(x_train, y_train)

    proba = pipe.predict_proba(x_test)[:, 1]
    auc = roc_auc_score(y_test, proba)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        {
            "pipeline": pipe,
            "numeric_cols": cols.numeric,
            "categorical_cols": cols.categorical,
            "target": "stroke",
            "roc_auc_test": float(auc),
        },
        out_path,
    )

    print(f"Saved: {out_path}")
    print(f"ROC-AUC (test): {auc:.4f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())