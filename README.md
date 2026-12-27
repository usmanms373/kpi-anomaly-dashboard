# 📡 5G Cell KPI Anomaly Detection Dashboard

A Python learning project that applies my RAN / KPI-monitoring background to network data analytics:
generate cell-level KPI data, explore it, detect anomalies with rule-based, statistical and ML methods,
and show the results in an interactive Streamlit dashboard.

> **Note:** All data in this project is **simulated** (synthetic hourly KPIs for 20 cells over 14 days,
> with anomalies injected on purpose). Results show how the methods behave on this data,
> not findings about a real network.

![Dashboard](dashboard.png)

## What it does

- **Data generation:** hourly KPIs per cell (PRB utilization, active users, DL throughput,
  RRC setup success rate, E-RAB drop rate) with a daily busy-hour profile and per-cell load differences.
- **Injected anomalies (ground truth):** cell outage, uplink interference, sleeping cell.
- **EDA:** busy-hour analysis, worst-cell ranking, anomaly visualisation (pandas, matplotlib).
- **Detection methods:**
  - SLA threshold rules (v1, and v2 with congestion-aware + zero-traffic rules)
  - Z-score per cell and hour
  - Robust z-score (median / MAD)
  - IsolationForest (scikit-learn)
- **Evaluation:** precision, recall and F1 against the injected ground truth.
- **Dashboard:** select a cell, KPI and detection method; alarms shown as red markers (Streamlit + Plotly).

## Method comparison (simulated data)

| Method | Precision | Recall | F1 | Alarms |
|---|---|---|---|---|
| SLA rules v1 | 0.23 | 0.68 | 0.34 | 230 |
| SLA rules v2 | 1.00 | 1.00 | 1.00 | 76 |
| Z-score | 1.00 | 0.41 | 0.58 | 31 |
| Robust z (MAD) | 0.71 | 0.99 | 0.82 | 106 |
| IsolationForest | 1.00 | 0.89 | 0.94 | 68 |

**What I learned from this table**
- Plain SLA thresholds raise many false alarms during busy-hour congestion and completely miss a
  sleeping cell (ratio KPIs look perfect when there is no traffic).
- Rules v2 score perfectly only because I designed the anomalies myself; real data is messier.
- A normal z-score misses longer events because the anomaly contaminates the baseline;
  median/MAD fixes this.
- IsolationForest gives a good balance without hand-written rules, but its `contamination`
  parameter was set close to the known anomaly rate, which would need tuning on real data.

## Files

| File | Content |
|---|---|
| `kpi_anomaly_analysis.ipynb` | Data generation, EDA, detection and evaluation (Google Colab) |
| `app.py` | Streamlit dashboard |
| `kpi_with_alarms.csv` | Simulated KPI data with alarm columns |
| `method_comparison.csv` | Precision / recall / F1 per method |
| `requirements.txt` | Python libraries for the dashboard |

## Run the dashboard

```
pip install -r requirements.txt
streamlit run app.py
```

## Tools

Python, pandas, NumPy, scikit-learn, matplotlib, Plotly, Streamlit, Google Colab, VS Code

## Next steps

- Test the methods on a public telecom KPI dataset
- Add more anomaly types and evaluate at event level, not only per hour
