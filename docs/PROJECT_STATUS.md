# CausalAI — Implementation Status and Demonstration Boundary

## 1. Current build

This ZIP contains a runnable local research prototype. Its application is implemented in Streamlit, with reusable Python modules under `src/causalai/`.

### Implemented and runnable

- Load the bundled synthetic industrial dataset.
- Upload a CSV into the active local session.
- Inspect schema, numeric summaries, missing values and duplicate records.
- Calculate a deterministic SHA-256 fingerprint of the active dataset representation.
- Run an Isolation Forest anomaly-screening baseline with configurable contamination and random seed.
- Inspect anomaly scores and flagged records; export scored data.
- Explore Pearson correlations and bivariate relationships.
- View the known generating graph for the bundled synthetic dataset.
- Fit a Random Forest regression baseline and compare model predictions for two cooling-efficiency scenarios.
- Generate downloadable JSON and CSV investigation summaries.
- Run automated tests for core loading, profiling, hashing, anomaly scoring and report generation.

## 2. Not implemented as complete services

The following items are research directions or proposed architecture, not implemented end-to-end services in this ZIP:

- General-purpose PC, NOTEARS or PCMCI causal discovery on uploaded datasets.
- Causal graph discovery, graph version registry and bootstrap edge-stability service.
- Identification-aware ATE estimation, treatment adjustment diagnostics and refutation workflow.
- Validated structural causal model and counterfactual engine.
- Evidence-calibrated root-cause ranking with expert verification.
- FastAPI service layer, persistent PostgreSQL database and multi-user authentication.
- Real-time ingestion, message queues, multi-site operation or direct machine-control integration.

## 3. Interpretation rules

Anomaly detection is a screening step. Correlation is association. The displayed known synthetic graph describes the bundled data generator only. The Scenario Lab is a predictive what-if demonstration and does not establish the effect of an actual intervention. A ranked candidate, when added in future, should be treated as an investigation priority rather than a confirmed physical cause.

## 4. Data and privacy

The included dataset is synthetic. Uploaded CSVs are read into the current application session. This local prototype does not provide production-grade access controls, persistent storage governance, encryption-at-rest guarantees or a formal deletion workflow. Do not upload confidential or sensitive industrial data to an unsecured deployment.

## 5. Verification

Run `python -m unittest discover -s tests -v` from the project root. Launch the UI with `streamlit run app/streamlit_app.py` or the supplied Windows launcher.
