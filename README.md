# Emergency Room Wait Time & Patient Flow Analysis (Canada)

## Overview
This project analyzes Canadian emergency department performance using CIHI NACRS data to understand demand growth, wait time variability, and patient flow bottlenecks across provinces.

## Data Sources
- CIHI Emergency Department Visits (2003–2021)
- CIHI NACRS Emergency Department Performance (2024–2025)

## Analytical Objectives
1. Analyze long-term ED visit volume trends and demand pressure
2. Evaluate provincial wait time performance using median and 90th percentile LOS
3. Identify patient flow bottlenecks within emergency departments
4. Assess recent system stress using 2024–2025 metrics
5. Translate complex metrics into executive dashboards and interactive tools

## Tools Used
- Python (Pandas, Matplotlib, Seaborn, Bokeh)
- Streamlit

## Outputs
- Cleaned analytical datasets
- Interactive visualizations
- Executive dashboards
- Exploratory analytics app

## Next Steps
- Province-level demand trend analysis
- Interactive Canada heat map
- Predictive wait time modeling

## Analysis Highlights

* **ED Volume Trends:** Identified long‑term growth patterns in ED usage
* **Wait Time Performance:** Compared median vs 90th percentile LOS to surface extreme delays
* **Patient Flow Bottlenecks:** Highlighted admission‑driven congestion points
* **Recent System Stress:** Province‑level analysis of 2024–2025 pressure points

All insights are supported by clean, labeled visualizations.


## Streamlit Dashboard

An interactive dashboard built for non‑technical stakeholders:

* Province filter (recent data only)
* KPI summary cards
* Interactive trend and performance charts
* Bottleneck and system stress views

Run locally:

```
streamlit run streamlit_app/app.py
```


## Key KPIs Tracked

| KPI                   | Description                   |
| --------------------- | ----------------------------- |
| ED Visit Volume       | Total and segmented ED demand |
| Median LOS            | Typical patient experience    |
| 90th Percentile LOS   | System stress indicator       |
| Admission Rate        | Flow and congestion driver    |
| Monthly Volume Trends | Short‑term demand changes     |

---

## Who This Project Is For

* Hiring managers evaluating data analyst or analytics candidates
* Healthcare operations or policy teams
* Recruiters looking for applied, business‑focused analytics work

---

## Author

**Vinit Milishia**
Data Analyst / Software Engineer

