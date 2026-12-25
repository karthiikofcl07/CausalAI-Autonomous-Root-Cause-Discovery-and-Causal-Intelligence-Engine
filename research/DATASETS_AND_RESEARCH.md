# Dataset & Research Dossier

## A. Recommended datasets

### 1. Included synthetic known-DAG dataset
File: `data/synthetic/causal_industrial_demo.csv`

Generated locally from an explicit structural mechanism with relationships between ambient temperature, load, maintenance, cooling efficiency, machine temperature, vibration, energy use and production output. This is the main offline teaching and algorithm-validation dataset. The data generator is documented in the notebook. Because the generating equations are known, it can support graph-recovery and intervention tests. It is not real factory data.

### 2. UCI AI4I 2020 Predictive Maintenance
Official page: https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset
- 10,000 observations; multivariate industrial predictive-maintenance benchmark.
- Repository describes it as synthetic data reflecting real predictive maintenance.
- Variables include air/process temperature, rotational speed, torque, tool wear and failure-mode labels.
- License: CC BY 4.0; cite the UCI dataset DOI 10.24432/C5HS5C.
- Caveat: the unified machine-failure label combines multiple failure modes; it does not reveal a causal ground-truth graph. Use for predictive/anomaly baselines, not causal truth.

Download helper: `scripts/download_ai4i.py`. It uses `ucimlrepo` and stores the original file under `data/raw/` if the package can retrieve it. Review the license and cite UCI in reports.

### 3. NASA C-MAPSS turbofan degradation
Official repository: https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/
- Simulated run-to-failure trajectories under different operating conditions and fault modes.
- Useful for degradation trends, remaining-useful-life research and temporal anomaly experiments.
- Not automatically an intervention-identified causal dataset. Review dataset-specific documentation and citation requirements before use.

## B. Core methods and reading
1. **PC algorithm** — constraint-based causal discovery; causal-learn documentation: https://causal-learn.readthedocs.io/en/latest/search_methods_index/Constraint-based%20causal%20discovery%20methods/PC.html
2. **PCMCI / PCMCI+** — time-series causal discovery; Tigramite documentation: https://jakobrunge.github.io/tigramite/
3. **Causal inference workflow** — DoWhy: https://www.pywhy.org/dowhy/
4. **EconML** — heterogeneous treatment effect estimation: https://econml.azurewebsites.net/
5. **NOTEARS** — Zheng et al., “DAGs with NO TEARS: Continuous Optimization for Structure Learning,” NeurIPS 2018. Paper: https://arxiv.org/abs/1803.01422
6. **Causal inference for time series** — Runge et al., Nature Reviews Earth & Environment (2023), DOI: https://doi.org/10.1038/s43017-023-00431-y

## C. Reading questions
For each paper/method, record:
- What causal assumptions are required?
- Is the data cross-sectional or time-series?
- Can the method represent latent confounders?
- What conditional independence test or score is used?
- What graph output is identifiable (DAG, CPDAG, PAG, time-series graph)?
- How does it scale with variables and samples?
- How is uncertainty/stability assessed?
- What failure cases are reported?

## D. Suggested experiment matrix
| Experiment | Dataset | Method | Ground truth? | Metrics |
|---|---|---|---|---|
| Graph recovery | Included synthetic | PC / NOTEARS | Yes, known generator graph | SHD, edge P/R |
| Lagged link recovery | Synthetic time series extension | PCMCI | Yes, known lag graph | link P/R |
| Anomaly baseline | Synthetic + AI4I | IF / robust z-score | Synthetic labels / AI4I failure labels | PR-AUC, F1 |
| Effect estimation | Synthetic SCM | SCM / regression baseline | Yes, known equations | bias, RMSE |
| Generalisation | NASA C-MAPSS | time-series methods | Partial labels / run-to-failure | task-specific metrics |

## E. Research integrity
Do not report synthetic results as industrial field performance. Do not claim that a discovered observational edge is proven causal. Record data provenance, license, preprocessing, exclusions and all assumptions. Include failed experiments and limitations in the final report.
