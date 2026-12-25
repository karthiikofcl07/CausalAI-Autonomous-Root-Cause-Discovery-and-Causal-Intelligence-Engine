"""Download UCI AI4I 2020 using ucimlrepo. Run: pip install ucimlrepo"""
from pathlib import Path
import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "data" / "raw"
OUT.mkdir(parents=True, exist_ok=True)

try:
    from ucimlrepo import fetch_ucirepo
except ImportError as exc:
    raise SystemExit("Install dependency first: pip install ucimlrepo") from exc

dataset = fetch_ucirepo(id=601)
features = dataset.data.features
targets = dataset.data.targets
combined = pd.concat([features, targets], axis=1)
path = OUT / "ai4i2020.csv"
combined.to_csv(path, index=False)
print(f"Saved {len(combined):,} rows to {path}")
print("Source: UCI AI4I 2020 Predictive Maintenance Dataset; DOI 10.24432/C5HS5C; CC BY 4.0.")
