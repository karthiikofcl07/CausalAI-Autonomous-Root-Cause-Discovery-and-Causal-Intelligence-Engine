"""Structured investigation report generation."""
from __future__ import annotations
from datetime import datetime, timezone
import json


def build_report(frame, dataset_name: str, dataset_hash: str, config: dict) -> dict:
    flagged = frame[frame.get("anomaly_flag", 0) == 1] if "anomaly_flag" in frame else frame.iloc[0:0]
    report = {
        "project": "CausalAI",
        "report_type": "prototype_investigation_summary",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "dataset": {"name": dataset_name, "rows": int(len(frame)), "sha256": dataset_hash},
        "analysis": {
            "method": config.get("algorithm", "Not executed"),
            "configuration": config,
            "anomaly_count": int(len(flagged)),
            "anomaly_rate_pct": round(float(len(flagged) / max(len(frame), 1) * 100), 2),
        },
        "interpretation": "Anomaly flags identify observations for further investigation; they do not establish a physical root cause.",
        "limitations": [
            "The included demonstration dataset is synthetic.",
            "Observational associations do not establish causal effects.",
            "A candidate causal explanation requires domain review and appropriate identification or intervention evidence.",
            "This prototype is decision-support software and does not control industrial equipment.",
        ],
    }
    return report


def report_json(report: dict) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False)
