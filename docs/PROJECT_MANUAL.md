# CausalAI — Project Manual

> **Implementation note:** This ZIP now includes a runnable local Streamlit prototype. The current application implements CSV inspection, Isolation Forest anomaly screening, association visualisation, model-based scenario comparison and structured report export. The wider causal discovery, causal effect, graph registry, API and governance capabilities described below remain research design or future implementation unless explicitly marked otherwise. See `PROJECT_STATUS.md`.

## 1. Executive summary
CausalAI is a decision-support platform for investigating complex operational incidents. It combines (1) data quality checks, (2) anomaly detection, (3) causal structure learning, (4) causal effect / counterfactual analysis, and (5) evidence-backed root-cause hypotheses. The first target domain is industrial manufacturing because sensor streams, machine conditions and production outcomes provide a clear engineering use case.

The system is an **investigation assistant**, not an oracle. It proposes and ranks explanations under explicit assumptions. A qualified engineer must verify the proposed cause before acting.

## 2. Problem statement
Industrial monitoring tools commonly alert on individual abnormal readings. An operator still has to connect the events, distinguish upstream drivers from downstream symptoms, compare competing explanations and estimate which intervention may help. CausalAI aims to shorten that investigation loop while exposing evidence and uncertainty.

## 3. Objectives
- Ingest time-stamped operational data from CSV or a simulated stream.
- Validate schema, units, missingness, duplicates and data quality.
- Detect anomalous observations and time windows.
- Estimate candidate causal structures using suitable algorithms.
- Represent candidate relationships as a graph with assumptions and confidence metadata.
- Estimate effects of interventions where identification assumptions are defensible.
- Compare counterfactual / what-if scenarios.
- Rank root-cause hypotheses and present supporting and contradicting evidence.
- Evaluate every module against baselines and known synthetic ground truth.

## 4. Scope and non-goals
**In scope:** offline dataset analysis, industrial-style tabular/time-series exploration, anomaly-screening baseline, association visualisation, model-based scenario demonstration, report export and causal discovery research experiments. The delivered dashboard is a local Streamlit prototype.

**Out of scope for the student prototype:** direct machine control, safety-critical automation, guaranteed causal diagnosis, deployment on production equipment without validation, medical or financial decisions.

## 5. User stories
1. As a reliability engineer, I upload a machine dataset and receive a data-quality profile.
2. As an operator, I see when variables deviate from their normal range.
3. As an analyst, I inspect a candidate causal graph and its assumptions.
4. As an engineer, I compare interventions such as improving cooling efficiency.
5. As a reviewer, I inspect the source observations, model version, metrics and limitations behind each report.

## 6. Functional modules
### M1 — Data ingestion
CSV upload, schema mapping, timestamp parsing, unit metadata, dataset versioning and validation. Never silently overwrite raw source data.

### M2 — Data quality and feature engineering
Missingness, duplicates, impossible values, outlier flags, rolling means/standard deviations, lagged variables, operating-regime labels and scaling. Preserve raw and transformed versions.

### M3 — Anomaly detection
Start with Isolation Forest as an unsupervised baseline. Compare with robust z-score / rolling thresholds. An autoencoder can be an extension if sufficient representative normal data exists. Evaluate precision/recall only when labels exist; otherwise use expert review and synthetic injected anomalies.

### M4 — Causal discovery
Use domain knowledge and suitable algorithms:
- PC: constraint-based discovery under assumptions including causal Markov, faithfulness and a suitable conditional-independence test.
- NOTEARS: continuous optimisation formulation for learning a weighted DAG under modelling assumptions.
- PCMCI: time-series causal discovery for lagged relationships, with conditional-independence tests and false-discovery controls.
Do not run every algorithm blindly. Select based on data type, sample size, temporal structure, latent confounding risk and assumptions. Report equivalence classes / unresolved edge directions where applicable.

### M5 — Causal graph management
Store nodes, edges, method, parameters, data window, edge orientation status, test statistic / p-value where applicable, and provenance. Visualise with React Flow or NetworkX.

### M6 — Effect estimation and counterfactuals
Use a structural causal model or a defensible identification strategy. Define treatment, outcome, confounders and estimand before estimating effects. Apply refutation/sensitivity checks. A scenario simulator is not automatically a causal estimate: distinguish model-based scenario projections from identified causal effects.

### M7 — Root-cause ranking
Combine upstream position, anomaly timing, estimated effects, historical similarity, domain constraints and uncertainty. Keep ranking explainable. Show alternative hypotheses and missing evidence; do not label a hypothesis as confirmed without intervention or strong external evidence.

### M8 — Explanation and reporting
Generate a structured report from deterministic analysis outputs. If an LLM is added, constrain it to provided evidence, require citations to row ranges / graph edges, and label generated recommendations as suggestions.

### M9 — Monitoring and governance
Track model versions, data drift, graph stability, false alarms, latency, user feedback and audit history.

## 7. Proposed system architecture

The current runnable application is a single-process Streamlit interface that calls Python analysis modules directly. The broader layered architecture shown in the diagrams is the target research architecture, not a claim that every component is deployed in this build.
See `architecture/system_architecture.png` and `architecture/investigation_flow.png`.

Pipeline:
1. Data sources → ingestion/validation.
2. Validated records → feature pipeline.
3. Features → anomaly detection.
4. Relevant variables/windows → causal discovery.
5. Candidate graph → causal graph store.
6. Graph + assumptions → effect estimation / counterfactual analysis.
7. Evidence → hypothesis ranking.
8. Results → API, dashboard and auditable report.
9. Monitoring tracks model/data/graph quality.

## 8. Technology stack

**Used in the current prototype:** Python, Streamlit, pandas, NumPy, scikit-learn and Plotly.

**Recommended for future research extensions:**
- Python 3.10 or 3.11
- pandas, NumPy, SciPy, scikit-learn
- causal-learn (PC and related methods)
- DoWhy / EconML for causal inference workflows
- Tigramite for time-series causal discovery
- NetworkX for graph operations
- FastAPI backend; React + Tailwind frontend
- PostgreSQL for projects, datasets, graph versions and reports
- Plotly / React Flow for visualisation
- MLflow (optional) for experiment tracking

Build the notebook and reproducible Python pipeline first. Add a web product only after the scientific workflow is validated.

## 9. Data strategy
Use three data tiers:
1. **Synthetic known-DAG data** (included): validate whether methods recover known relationships and whether counterfactual calculations behave as expected.
2. **Public benchmark data** (download separately): UCI AI4I 2020, NASA C-MAPSS or other appropriate time-series data.
3. **Domain-validated data** (future): real sensor records with maintenance logs, interventions and expert labels.

Caution: UCI AI4I 2020 is synthetic, has 10,000 rows and 14 columns, and the repository notes the unified failure label can hide which failure mode caused an event. It is useful for predictive maintenance benchmarking, not a ground-truth causal graph. NASA C-MAPSS is a simulated run-to-failure turbofan dataset; it is useful for prognostics/time-series experiments but not automatically a causal benchmark.

## 10. Evaluation plan
### Anomaly detection
- Labelled: precision, recall, F1, PR-AUC, false alarms per operating hour.
- Unlabelled: expert review, injected anomaly recovery, stability under noise.

### Causal discovery
On synthetic data with known graph: adjacency precision/recall, orientation precision/recall, Structural Hamming Distance (SHD), and sensitivity to sample size/noise/confounding. State the graph equivalence and scoring convention.

### Effect estimation
On simulated data with known structural equations: bias, RMSE and confidence interval coverage for known intervention effects. Include refutation and sensitivity checks.

### Root cause ranking
Top-1 / Top-3 ranking accuracy against known simulated initiating causes, plus calibration and human review.

### Product
Latency, throughput, reproducibility, audit completeness and usability testing.

## 11. Research questions
- Does anomaly-window conditioning improve causal discovery compared with analysing the full dataset?
- How stable are discovered edges across time windows and bootstrap resamples?
- Can temporal ordering and domain constraints reduce false root-cause candidates?
- How do PC, NOTEARS and PCMCI compare on known-DAG synthetic systems?
- Does uncertainty-aware ranking improve Top-3 root-cause recall?
- How sensitive are estimated intervention effects to unobserved confounding?

## 12. Suggested 14-week schedule
| Week | Work |
|---|---|
| 1 | Literature review, problem definition, dataset audit |
| 2 | Synthetic structural model and baseline data pipeline |
| 3 | Data quality, feature engineering, visual analytics |
| 4 | Baseline anomaly detection |
| 5–6 | PC / NOTEARS causal discovery experiments |
| 7 | Time-series method exploration (PCMCI) |
| 8 | Graph storage, visualisation and stability analysis |
| 9–10 | Effect estimation, counterfactual and refutation tests |
| 11 | Root-cause ranking and evidence report |
| 12 | API and dashboard prototype |
| 13 | Evaluation, ablation study, error analysis |
| 14 | Documentation, demo, paper and presentation |

## 13. Risks and mitigations
- **Hidden confounding:** document assumptions, use sensitivity analysis, seek intervention data.
- **Non-stationarity:** segment operating regimes and test graph stability.
- **Low sample size:** use parsimonious variable sets and bootstrap stability.
- **Class imbalance:** use suitable metrics and avoid accuracy-only reporting.
- **Spurious correlations:** include negative controls, domain constraints and independent validation.
- **LLM hallucination:** use structured evidence, deterministic outputs and report provenance.
- **Unsafe recommendations:** human approval only; never control machinery from this student prototype.

## 14. Expected deliverables
- Reproducible notebook and Python source.
- Synthetic known-DAG dataset and dataset acquisition scripts.
- Dataset cards and literature review.
- Architecture and module diagrams.
- Evaluation report and ablation study.
- Runnable local Streamlit dashboard prototype.
- Proposed API and persistent backend design for a future phase.
- Final report, poster, demo video and GitHub repository.

## 15. What counts as a real contribution?
Do not claim novelty merely because multiple known algorithms are connected. A defensible contribution could be a carefully evaluated anomaly-window-aware causal discovery and uncertainty-aware root-cause ranking procedure. Compare it to baselines, run ablations, quantify uncertainty and disclose limitations. Novelty must be established through a literature review, not assumed.
