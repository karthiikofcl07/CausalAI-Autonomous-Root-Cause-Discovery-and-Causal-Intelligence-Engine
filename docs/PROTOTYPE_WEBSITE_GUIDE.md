# CausalAI Prototype Website — User Guide

## Access

The delivered prototype is a local web application. It is not currently accompanied by a verified public deployment URL. To open it, launch `run_app.bat` on Windows or run:

```bash
streamlit run app/streamlit_app.py
```

The application normally becomes available at `http://localhost:8501` on the same computer.

## Main pages

1. **Overview** — active dataset summary, key quality indicators and a time-series preview when compatible columns exist.
2. **Dataset Studio** — upload a CSV, load the bundled example, inspect schema and descriptive statistics, and export the active dataset.
3. **Anomaly Lab** — configure and run the Isolation Forest baseline, inspect flagged observations and export scores.
4. **Relationship Explorer** — inspect numerical correlations, bivariate plots and the known synthetic generating graph.
5. **Scenario Lab** — compare fitted regression predictions for two cooling-efficiency values.
6. **Investigation Report** — download a JSON report and a compact CSV summary.
7. **Project Notes** — review what is implemented and what remains a research extension.

## Suggested demonstration sequence

1. Open Overview and review the bundled dataset summary.
2. Open Dataset Studio and inspect the data-quality profile.
3. Open Anomaly Lab and run the default Isolation Forest configuration.
4. Review the flagged records and export the scored CSV.
5. Open Relationship Explorer and inspect the correlation matrix.
6. Open Scenario Lab and compare two cooling-efficiency settings.
7. Open Investigation Report and download the JSON output.

## Upload format

A CSV file is required. For anomaly detection, the application uses recognised industrial numeric columns when present; otherwise it falls back to available numeric columns. At least two usable numeric features are required. Scenario Lab requires `ambient_temp_c`, `load_ratio`, `maintenance_recent`, `cooling_efficiency` and `machine_temp_c`.

## Deployment note

The application can be deployed to a compatible Streamlit hosting environment, but public deployment should be performed only after reviewing data exposure, access controls, file handling, resource limits and privacy requirements. Do not upload confidential industrial data to an unsecured public instance.
