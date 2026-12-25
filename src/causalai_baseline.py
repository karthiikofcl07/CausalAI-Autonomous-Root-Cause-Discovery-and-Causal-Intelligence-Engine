"""Small baseline utilities used by the CausalAI notebook."""
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

FEATURES = [
    "ambient_temp_c", "load_ratio", "maintenance_recent",
    "cooling_efficiency", "machine_temp_c", "vibration_mm_s",
    "energy_kwh", "production_units_hr"
]

def score_anomalies(frame: pd.DataFrame, contamination: float = 0.04):
    x = frame[FEATURES].copy()
    x = x.fillna(x.median(numeric_only=True))
    scaler = StandardScaler()
    z = scaler.fit_transform(x)
    model = IsolationForest(
        n_estimators=200, contamination=contamination, random_state=42
    )
    labels = model.fit_predict(z)
    scores = -model.score_samples(z)
    result = frame.copy()
    result["anomaly_flag"] = (labels == -1).astype(int)
    result["anomaly_score"] = scores
    return result, model, scaler
