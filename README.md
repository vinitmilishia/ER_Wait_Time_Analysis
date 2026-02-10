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
- Power BI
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

______________________________________________________________________

# Emergency Room Wait Time & Patient Flow Analysis (Canada)

## One‑Line Summary

End‑to‑end data analytics project analyzing Emergency Department wait times, visit volumes, and patient flow using Canadian NACRS data, delivered through Python notebooks and an interactive Streamlit dashboard.

---

## Why This Project Matters

Emergency Departments face chronic overcrowding and long wait times. This project demonstrates how healthcare data can be transformed into actionable insights to:

* Identify system bottlenecks
* Track performance over time
* Support operational and policy decisions

The focus is on **clear analysis, strong visuals, and decision‑ready storytelling**, not academic modeling.

---

## What This Project Shows

**Core Skills Demonstrated**

* Real‑world data cleaning from messy Excel sources
* KPI design and schema standardization
* Exploratory and performance analysis
* Interactive visualization and dashboards
* Business‑focused communication of insights

**Tools Used**

* Python (Pandas, NumPy)
* Bokeh & Plotly
* Streamlit
* Jupyter Notebooks

---

## Data Used

**Source:** Canadian Institute for Health Information (CIHI) – NACRS

**Files:**

* Historical ED data (2003–2022): long‑term trends, no province granularity
* Recent ED data (Apr 2024–Mar 2025): monthly system data with province breakdown

Both raw Excel files are cleaned and standardized into analysis‑ready CSVs.

---

## Project Structure

```
├── data/
│   ├── raw/                # Original NACRS Excel files
│   └── cleaned/            # Analysis‑ready CSVs
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_ed_volume_trends.ipynb
│   ├── 03_wait_time_performance.ipynb
│   ├── 04_patient_flow_bottlenecks.ipynb
│   ├── 05_recent_system_stress_2024_2025.ipynb
│   ├── 06_province_comparison.ipynb
│   ├── 07_kpi_summary_tables.ipynb
│   └── 08_export_visuals.ipynb
│
├── streamlit_app/           # Interactive dashboard
├── visuals/exported_charts/
└── requirements.txt
```

---

## Analysis Highlights

* **ED Volume Trends:** Identified long‑term growth patterns in ED usage
* **Wait Time Performance:** Compared median vs 90th percentile LOS to surface extreme delays
* **Patient Flow Bottlenecks:** Highlighted admission‑driven congestion points
* **Recent System Stress:** Province‑level analysis of 2024–2025 pressure points

All insights are supported by clean, labeled visualizations.

---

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

---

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

This project was built as a portfolio‑grade case study and is suitable for technical interviews, recruiter reviews, and stakeholder demos.



_______________________________________________________ 

# Emergency Room Wait Time & Patient Flow Analysis

## Project Overview

This project analyzes Emergency Department (ED) wait times, visit volumes, and patient flow patterns using Canadian NACRS data. The goal is to identify system bottlenecks, understand trends over time, and present insights through both analytical notebooks and an interactive Streamlit dashboard.

The project is designed to demonstrate end-to-end data analytics skills including data cleaning, schema design, exploratory analysis, visualization, and stakeholder-ready presentation.

---

## Data Sources

The project uses **two Excel data files** provided by NACRS:

1. **Historical ED Data**

   * Multi-year aggregated ED visit data
   * No province-level granularity
   * Used for long-term trend analysis

2. **Recent ED Data (April 2024 – March 2025)**

   * Monthly system-level ED data
   * Includes province / territory breakdown
   * Used for system stress and recent performance analysis

After cleaning, the data is stored as **two standardized CSV files** for downstream analysis.

---

## Project Structure

```
├── data/
│   ├── raw/
│   │   ├── historical_ed_data.xlsx
│   │   └── nacrs_2024_2025.xlsx
│   ├── cleaned/
│   │   ├── historical_cleaned.csv
│   │   └── recent_cleaned.csv
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_ed_volume_trends.ipynb
│   ├── 03_wait_time_performance.ipynb
│   ├── 04_patient_flow_bottlenecks.ipynb
│   ├── 05_recent_system_stress_2024_2025.ipynb
│   ├── 06_province_comparison.ipynb
│   ├── 07_kpi_summary_tables.ipynb
│   └── 08_export_visuals.ipynb
│
├── streamlit_app/
│   ├── app.py
│   ├── pages/
│   │   ├── 01_Overview.py
│   │   ├── 02_ED_Volume_Trends.py
│   │   ├── 03_Wait_Time_Performance.py
│   │   ├── 04_Patient_Flow_Bottlenecks.py
│   │   └── 05_Recent_System_Stress.py
│   └── style.css
│
├── visuals/
│   └── exported_charts/
│
├── requirements.txt
└── README.md
```

---

## Notebook Breakdown

### Notebook 01 – Data Cleaning & Schema Standardization

* Loads raw Excel files
* Cleans and reshapes multiple NACRS tables
* Applies a consistent column schema
* Adds provenance flags such as `data_source_table`
* Outputs cleaned CSV files

### Notebook 02 – ED Volume Trends

* Annual and monthly ED visit trends
* Volume comparisons by acuity and disposition
* Long-term demand growth analysis

### Notebook 03 – Wait Time Performance

* Median vs 90th percentile length of stay
* Performance differences by acuity and admission status
* Identification of extreme wait time patterns

### Notebook 04 – Patient Flow Bottlenecks

* Admission vs discharge flow analysis
* High-impact bottleneck identification
* Relationship between admission rates and wait times

### Notebook 05 – Recent System Stress (2024–2025)

* Province-level filtering
* Monthly system pressure indicators
* Recent spikes in ED volumes and LOS

### Notebook 06 – Province Comparison

* Cross-province ED performance comparison
* Identification of relative outliers

### Notebook 07 – KPI Summary Tables

* Executive-ready KPI tables
* Aggregated metrics for leadership review

### Notebook 08 – Export Visuals

* Exports charts to `/visuals/exported_charts/`
* Formats visuals for PowerPoint or reports

---

## Streamlit Application

The Streamlit app provides an interactive, stakeholder-friendly interface:

**Key Features:**

* Province filter (available for recent data only)
* KPI cards for ED volume and wait times
* Interactive trend and performance charts
* Bottleneck and system stress highlights

To run the app:

```
streamlit run streamlit_app/app.py
```

---

## Data Dictionary (Core Fields)

| Column Name        | Description                              |
| ------------------ | ---------------------------------------- |
| fiscal_year        | Reporting fiscal year                    |
| month              | Month of activity (recent data only)     |
| province           | Province or territory (recent data only) |
| main_problem       | Primary ED presenting issue              |
| triage_level       | CTAS acuity level                        |
| visit_disposition  | Admitted or discharged                   |
| ed_visits          | Number of ED visits                      |
| median_los_minutes | Median length of stay                    |
| p90_los_minutes    | 90th percentile length of stay           |
| data_source_table  | Original NACRS table source              |

---

## Tools & Technologies

* Python (Pandas, NumPy)
* Bokeh & Plotly for visualization
* Streamlit for dashboarding
* Jupyter Notebooks
* Power BI-ready visual exports

---

## Use Cases

* Healthcare operations analysis
* ED performance monitoring
* System bottleneck identification
* Executive and policy-level reporting

---

## Author

Vinit Milishia

This project was built as a portfolio-grade analytics case study suitable for data analyst, data scientist, and healthcare analytics roles.




# Data Files

## A. `historical_cleaned.csv` (2003–2004 to 2021–2022)

**Grain**
One row per **fiscal year × CTAS × disposition × age group × sex × main problem**

### Columns

| Column name        | Type   | Description                                 |
| ------------------ | ------ | ------------------------------------------- |
| `fiscal_year`      | string | Fiscal year (e.g. `2019-2020`)              |
| `ctas_level`       | int    | CTAS level (1–5)                            |
| `disposition`      | string | Admitted / Not Admitted                     |
| `age_group`        | string | Age group (`0–17`, `18–44`, `45–64`, `65+`) |
| `sex`              | string | Male, Female, Unknown                       |
| `main_problem`     | string | Standardized CIHI problem category          |
| `ed_visits`        | int    | Number of ED visits                         |
| `avg_los_hours`    | float  | Average length of stay (hours)              |
| `median_los_hours` | float  | Median length of stay (hours)               |

---

## B. `recent_cleaned.csv` (April 2024 – March 2025)

**Grain**
One row per **month × CTAS × age group × sex × main problem**

### Columns

| Column name        | Type   | Description                             |
| -------------------| ------ | ----------------------------------------|
| `fiscal_year`      | string | Fiscal year (e.g. `2024-2025`)          |
| `month`            | string | Month (`Month YYYY`, e.g. `April 2024`) |
| `ctas_level`       | int    | CTAS level (1–5)                        |
| `age_group`        | string | CIHI age bucket                         |
| `sex`              | string | Male / Female                           |
| `main_problem`     | string | ED presenting problem                   |
| `disposition`      | string | Admitted / Not Admitted                 |
| `ed_visits`        | int    | Visit count                             |
| `median_los_hours` | float  | Median length of stay (hours)           |
| `p90_los_hours`    | float  | 90th percentile length of stay (hours)  |
| `admission_rate`   | float  | Percentage admitted                     |

---

### Notes

* Column names match CSV headers exactly
* Length of stay (LOS) values are expressed in **hours**
* Admission rate is a proportion expressed as a percentage
* Median LOS is represents the typical ED patient experience.
* Average LOS is reflects overall system strain, influenced by prolonged stays.
* p90 LOS is highlights long waits experienced by the most delayed patients.

































Being a presentation expert make me a creative, smart and attractive presentation for my capstone project on "Emergency Room Wait Time & Patient Flow Analysis" here is presentation guidelines required by institute where i need to submit this "Deliverables PowerPoint Presentation Including: The chosen industry Key points Screenshots of visualizations Screenshots of code Analysis and conclusions Ensure visuals are clear and properly labeled. Dashboard (Optional): If you’re comfortable with tools like Tableau or Streamlit, use them to create an interactive dashboard. Github (Optional): Include a walkthrough of your code after the PowerPoint presentation, or upload it to your GitHub to share on your resume or LinkedIn. " I already created dashboard in streamlit, i have proper github repo which include all the required files. i am provide the file structure here 
├── data/
│   ├── raw/
│   │   ├── historical_ed_data.xlsx
│   │   └── nacrs_2024_2025.xlsx
│   ├── cleaned/
│   │   ├── historical_cleaned.csv
│   │   └── recent_cleaned.csv
│
├── notebooks/
│   ├── 01_data_loading_cleaning.ipynb
│   ├── 02_eda_historical.ipynb
│   ├── 03_eda_recent.ipynb
│   ├── 04_visualizations.ipynb
│   ├── 05_ed_volume_trends.ipynb
│   ├── 06_wait_time_performance.ipynb
│   ├── 07_patient_flow_bottlenecks.ipynb
│   └── 08_recent_system_stress_2024_2025.ipynb
│
├── streamlit_app/
│   ├── app.py
│   ├── pages/
│   │   ├── 01_Overview.py
│   │   ├── 02_Patient_Flow_Bottlenecks.py
│   │   ├── 03_Patient_Flow.py
│   │   ├── 04_Recent_System_Stress.py
│   │   ├── 05_Wait_Time_Performance.py
│   │   ├── 06_Congestion_Drivers.py
│   │   └── 07_Demographics.py
│   └── style.css
│
├── visuals/
│   └── exported_charts/
│
├── requirements.txt
└── README.md

from this help me to make presentation which i can present in max 4 to 5 min as per this submission guidelines "create a mp4 video In your video, please walk through a presentation that you created summarizing your project. You can also record a walk through of your Google Colab code after the presentation and/or add the code to your GitHub for inclusion in your resume or LinkedIn profile. However, in industry, information will often be presented in a slide deck format, so presenting your project in this format will be great for your job portfolio!

Please ensure that your Presentation covers the following:

* The chosen industry
* Key points
* Screenshots of visualizations
* Screenshots of code
* Analysis and conclusions
" you can find the charts and objective of analysis and visualization from my ipynb files. my datasets include 1.NACRS Emergency Department Visits: Volumes and Median Lengths of Stay, 2003–2004 to 2021–2022 — Supplementary Statistics and 2.NACRS Emergency Department Visits and Lengths of Stay by Province/Territory, 2024–2025 (Q1 to Q4)"






I want a modern story telling design but also its impressive for recruiter as my main goal is to showcase my data analytics and visulization skills for data analyst and data sciencist roles. but it should be professional, engaging and looks better as per todays industry.

Sure I have my charts ready with small description like 2-3 bullet points. i will provide titles of charts so you can leave on me to add the image and description in slides. just tell me here you can add this chart with title name and its description. here is chart titles 1.Emergency Department Utilization & Length of Stay Dashboard which include 4 chars a.ED Visit Volume Over Time, b.Median LOS by CTAS Level, c. Median LOS by Detailed Disposition, d. Median LOS: Admitted vs Non-Admitted", 2. Monthly ED Visits (2024–2025), 3.ED Visits by Age and Sex, 4. Top 10 Emergency Department Main Problems by Length of Stay, 5.Admission Rate vs 90th Percentile LOS by Main Problem, 6. Emergency Department Visit Volumes by Province and CTAS Level (2024–2025), 7.Median vs 90th Percentile ED Length of Stay (2024–2025), 8. Patient Flow Bottlenecks by Main Problem, 9. Monthly Emergency Department Visits (2024–2025)

I am submitting this as healthcare analytics for a now but I will extend this as a data science and machine learing as my capstone 2 and 3. 