# CausalAI — Architecture Specification

## 1. Current runnable prototype

The delivered application is a single-process Streamlit application. The UI calls reusable Python modules directly; there is no separately deployed API service or database in this build.

```text
User
  |
  v
Streamlit Application
  |-- Dataset Studio ------> data_service.py
  |-- Anomaly Lab ---------> anomaly.py / scikit-learn
  |-- Relationship Explorer -> pandas / Plotly
  |-- Scenario Lab --------> RandomForestRegressor
  `-- Investigation Report -> reporting.py
             |
             v
       Session-scoped results / CSV and JSON downloads
```

## 2. Current module contracts

| Module | Input | Processing | Output |
|---|---|---|---|
| Dataset service | Bundled or uploaded CSV | Load, timestamp parsing, profiling, SHA-256 fingerprint | DataFrame and quality profile |
| Anomaly baseline | Numeric feature columns | Median imputation, scaling, Isolation Forest | Anomaly flag and score |
| Relationship explorer | Numeric columns | Pearson correlation and bivariate plotting | Descriptive visualisations |
| Scenario baseline | Cooling, ambient, load and maintenance fields | Random Forest regression | Model-based temperature predictions |
| Report builder | Dataset metadata and optional anomaly output | Structured summary and limitations | JSON / CSV download |

## 3. Research architecture (future extension)

A broader research architecture may add a feature pipeline, PC / NOTEARS / PCMCI causal discovery, graph provenance, bootstrap stability, identification-aware effect estimation, model-based counterfactuals and evidence-calibrated investigation ranking. Those components must be added and tested before being represented as implemented.

## 4. Proposed future service interfaces

- `POST /datasets` — register and validate a dataset.
- `GET /datasets/{id}/profile` — retrieve a data quality profile.
- `POST /runs/anomaly` — execute anomaly screening.
- `POST /runs/causal-discovery` — execute a configured discovery algorithm.
- `POST /runs/effect` — estimate a specified causal effect where identifiable.
- `GET /graphs/{id}` — retrieve a graph and provenance.
- `POST /investigations` — create a structured investigation.
- `GET /health` — service health.

These are proposed API contracts, not active endpoints in the current Streamlit build.

## 5. Data governance requirements for deployment

A production deployment would require authentication, role-based access, secure file handling, encryption, audit logging, retention and deletion policies, dependency management, monitoring, backups and human approval controls. The current local prototype should not be used to operate machinery or process sensitive production records without these controls.
