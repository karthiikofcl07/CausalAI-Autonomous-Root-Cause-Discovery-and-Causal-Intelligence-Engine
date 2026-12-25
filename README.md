# CausalAI

### Autonomous Root-Cause Discovery and Causal Intelligence Engine

CausalAI is an industrial research prototype designed to analyse machine data, identify unusual operating patterns, explore variable relationships and support structured investigations.

The project combines data analysis, machine learning and industrial monitoring concepts in a single interactive application.

## Overview

Industrial machines generate large amounts of operational data. Understanding unusual behaviour and investigating possible contributing factors can be challenging.

CausalAI provides a workspace for:

- Exploring industrial datasets.
- Identifying unusual observations.
- Analysing relationships between variables.
- Comparing model-based operating scenarios.
- Generating structured investigation reports.

## Features

| Module | Description |
|---|---|
| Dashboard | View dataset statistics and operating trends |
| Dataset Studio | Upload and inspect CSV datasets |
| Anomaly Lab | Detect unusual observations using Isolation Forest |
| Relationship Explorer | Explore correlations and variable relationships |
| Scenario Lab | Compare model-based temperature predictions |
| Investigation Reports | Generate and export analysis summaries |

## Application Preview

The application includes a dashboard and individual workspaces for dataset inspection, anomaly screening, relationship analysis and scenario exploration.

## Technology Stack

**Programming:** Python

**Frontend:** Streamlit

**Data Processing:** Pandas, NumPy

**Machine Learning:** Scikit-learn

**Visualisation:** Plotly, Matplotlib

**Research:** Jupyter Notebook, Statsmodels

## Project Structure

```text
CausalAI/
│
├── app/
│   └── streamlit_app.py
│
├── src/
│   └── causalai/
│       ├── data_service.py
│       ├── anomaly.py
│       └── reporting.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── synthetic/
│
├── notebooks/
│   └── CausalAI_End_to_End_Demo.ipynb
│
├── architecture/
│   ├── ARCHITECTURE.md
│   └── system_architecture.png
│
├── assets/
│   ├── diagrams/
│   └── sample_outcomes/
│
├── docs/
│   ├── PROJECT_MANUAL.md
│   ├── PROJECT_STATUS.md
│   ├── GLOSSARY.md
│   └── IMPLEMENTATION_CHECKLIST.md
│
├── research/
├── scripts/
├── tests/
│
├── requirements.txt
├── run_app.bat
├── run_app.ps1
├── index.html
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/CausalAI.git
```

### 2. Open the Project

```bash
cd CausalAI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app/streamlit_app.py
```

Open the application:

```text
http://localhost:8501
```

**Windows alternative:** Double-click `run_app.bat` to launch the application.

## Dataset

The project includes a synthetic industrial dataset containing 2,500 hourly observations.

It supports demonstrations of:

- Industrial data profiling.
- Temperature trend analysis.
- Anomaly detection.
- Variable relationship exploration.
- Model-based scenario comparison.

The project also includes an optional downloader for the UCI AI4I 2020 Predictive Maintenance Dataset.

## Research Methodology

The proposed CausalAI research workflow is:

```text
Industrial Dataset
       |
       v
Data Validation
       |
       v
Feature Engineering
       |
       v
Anomaly Detection
       |
       v
Relationship Analysis
       |
       v
Scenario Evaluation
       |
       v
Investigation Report
```

Advanced causal discovery and inference are planned research extensions.

## Current Development Status

| Component | Status |
|---|---|
| Dataset Upload | Implemented |
| Data Profiling | Implemented |
| Anomaly Detection | Implemented |
| Correlation Analysis | Implemented |
| Scenario Analysis | Implemented |
| Report Export | Implemented |
| General Causal Discovery | Planned |
| Causal Effect Estimation | Planned |
| Counterfactual Engine | Planned |
| Persistent Database | Planned |
| Real-Time Monitoring | Planned |

## Important Notes

- Anomaly detection identifies unusual observations, not confirmed root causes.
- Correlation does not establish causation.
- Scenario Lab generates model-based predictions, not verified intervention effects.
- The included demonstration dataset is synthetic.
- The application is a research prototype and is not designed to control industrial machinery.

## Testing

Run the automated tests using:

```bash
python -m unittest discover -s tests -v
```

## Documentation

Additional project information is available in:

- `docs/PROJECT_MANUAL.md`
- `docs/PROJECT_STATUS.md`
- `architecture/ARCHITECTURE.md`
- `research/DATASETS_AND_RESEARCH.md`

## Future Development

- PC and NOTEARS causal discovery.
- Time-series causal analysis using PCMCI.
- Causal graph visualisation and stability analysis.
- Identification-aware causal effect estimation.
- Counterfactual analysis.
- Evidence-based root-cause hypothesis ranking.
- Persistent experiment tracking.
- Secure multi-user deployment.

## License

This project is currently a research prototype. Add an appropriate open-source license before distributing it publicly.

## Author

**Karthikeyan Thirunavukkarasu**

Artificial Intelligence and Data Science

GitHub: https://github.com/karthiikofcl07

Portfolio: https://karthikeyanthirunavukaras.netlify.app/
