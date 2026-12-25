"""Dataset loading, validation and profiling utilities for CausalAI."""
from __future__ import annotations
import hashlib
from pathlib import Path
import pandas as pd

NUMERIC_COLUMNS = [
    "ambient_temp_c", "load_ratio", "maintenance_recent", "cooling_efficiency",
    "machine_temp_c", "vibration_mm_s", "energy_kwh", "production_units_hr",
]
RECOMMENDED_COLUMNS = ["timestamp", *NUMERIC_COLUMNS, "failure_event"]


def load_demo_dataset(project_root: Path) -> pd.DataFrame:
    path = project_root / "data" / "synthetic" / "causal_industrial_demo.csv"
    frame = pd.read_csv(path)
    if "timestamp" in frame.columns:
        frame["timestamp"] = pd.to_datetime(frame["timestamp"], errors="coerce")
    return frame


def prepare_uploaded_csv(uploaded_file) -> pd.DataFrame:
    frame = pd.read_csv(uploaded_file)
    if frame.empty:
        raise ValueError("The uploaded CSV contains no records.")
    if "timestamp" in frame.columns:
        frame["timestamp"] = pd.to_datetime(frame["timestamp"], errors="coerce")
    return frame


def profile_dataset(frame: pd.DataFrame) -> dict:
    numeric = frame.select_dtypes(include="number")
    return {
        "rows": int(len(frame)),
        "columns": int(frame.shape[1]),
        "missing_cells": int(frame.isna().sum().sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
        "numeric_columns": int(len(numeric.columns)),
        "memory_mb": round(float(frame.memory_usage(deep=True).sum()) / (1024**2), 2),
        "missing_by_column": frame.isna().sum().sort_values(ascending=False),
        "summary": numeric.describe().T,
    }


def dataframe_sha256(frame: pd.DataFrame) -> str:
    payload = frame.to_csv(index=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()
