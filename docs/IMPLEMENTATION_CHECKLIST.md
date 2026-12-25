# CausalAI — Implementation and Verification Checklist

## Local prototype
- [ ] Create a Python virtual environment.
- [ ] Install `requirements.txt`.
- [ ] Launch the Streamlit application.
- [ ] Confirm the included synthetic dataset loads.
- [ ] Inspect schema, missingness and descriptive statistics.
- [ ] Upload a separate test CSV and verify the preview.
- [ ] Run Isolation Forest and inspect anomaly scores.
- [ ] Export the scored dataset.
- [ ] Inspect correlation and bivariate plots.
- [ ] Run the model-based scenario comparison.
- [ ] Download the JSON investigation summary.
- [ ] Run automated tests.

## Research validation milestones
- [ ] Define synthetic structural equations and known DAGs.
- [ ] Generate multiple sample sizes, noise levels and confounding scenarios.
- [ ] Implement and configure causal discovery algorithms.
- [ ] Evaluate graph recovery using SHD and edge precision/recall.
- [ ] Measure bootstrap edge stability.
- [ ] Define treatment, outcome and estimand before effect estimation.
- [ ] Evaluate effect bias and interval coverage on known synthetic interventions.
- [ ] Compare full-period and anomaly-conditioned discovery to assess selection effects.
- [ ] Conduct robustness and sensitivity analyses.
- [ ] Obtain domain-expert review before operational interpretation.

## Production-readiness milestones
- [ ] Add API service and persistent data store.
- [ ] Add authentication and role-based authorisation.
- [ ] Add audit events, encryption and retention controls.
- [ ] Add secure deployment, monitoring, backups and incident procedures.
- [ ] Complete usability, security and load testing.
- [ ] Keep human approval between analytical output and operational action.
