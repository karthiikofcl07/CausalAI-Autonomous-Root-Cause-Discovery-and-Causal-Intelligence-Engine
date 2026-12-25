"""Anomaly detection baseline with explicit, reproducible configuration."""
from __future__ import annotations
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

DEFAULT_FEATURES = [
    "ambient_temp_c", "load_ratio", "maintenance_recent", "cooling_efficiency",
    "machine_temp_c", "vibration_mm_s", "energy_kwh", "production_units_hr",
]


def run_isolation_forest(frame: pd.DataFrame, contamination: float = 0.04, seed: int = 42):
    features = [c for c in DEFAULT_FEATURES if c in frame.columns]
    if len(features) < 2:
        features = frame.select_dtypes(include="number").columns.tolist()
        features = [c for c in features if c not in {"failure_event", "anomaly_flag", "anomaly_score"}]
    if len(features) < 2:
        raise ValueError("At least two numeric feature columns are required for anomaly detection.")
    x = frame[features].replace([float("inf"), float("-inf")], pd.NA)
    if x.dropna(how="all").empty:
        raise ValueError("Selected numeric features contain no usable values.")
    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("detector", IsolationForest(n_estimators=250, contamination=float(contamination), random_state=int(seed), n_jobs=-1)),
    ])
    labels = model.fit_predict(x)
    scores = -model.named_steps["detector"].score_samples(
        model.named_steps["scaler"].transform(model.named_steps["imputer"].transform(x))
    )
    result = frame.copy()
    result["anomaly_flag"] = (labels == -1).astype(int)
    result["anomaly_score"] = scores
    return result, {"features": features, "contamination": float(contamination), "seed": int(seed), "algorithm": "Isolation Forest", "n_estimators": 250}
