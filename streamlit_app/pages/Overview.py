import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

from utils.data_loader import load_historical
from utils.filters import province_filter  # optional


# -----------------------------
# Load and filter data
# -----------------------------
df = load_historical()
df = province_filter(df)

if "province" not in df.columns:
    st.info(
        "Province-level filtering is not available for this dataset "
        "due to reporting aggregation in CIHI."
    )


# -----------------------------
# Page header
# -----------------------------
st.header("Executive Overview")


# -----------------------------
# Total ED Visits
# -----------------------------
total_visits = int(df["ed_visits"].sum())

# -----------------------------
# LOS KPI with fallback
# -----------------------------
# Try avg_los_hours first
if "avg_los_hours" in df.columns and df["avg_los_hours"].notna().sum() > 0:
    avg_los_value = df["avg_los_hours"].mean()
    avg_los_display = f"{avg_los_value:.2f} hrs"
    los_label = "Average Length of Stay (hrs)"
# Fallback to median_los_hours
elif "median_los_hours" in df.columns and df["median_los_hours"].notna().sum() > 0:
    median_los_value = df["median_los_hours"].mean()
    avg_los_display = f"{median_los_value:.2f} hrs"
    los_label = "Median Length of Stay (hrs)"
# Fallback to Admission Rate
elif "admission_rate" in df.columns and df["admission_rate"].notna().sum() > 0:
    admission_rate_value = df["admission_rate"].mean()
    avg_los_display = f"{admission_rate_value:.2%}"
    los_label = "Average Admission Rate"
else:
    avg_los_display = "Data unavailable"
    los_label = "LOS / Admission Rate"


# -----------------------------
# Display KPIs
# -----------------------------
col1, col2 = st.columns(2)
col1.metric("Total ED Visits", f"{total_visits:,}")
col2.metric(los_label, avg_los_display)


# -----------------------------
# Trend chart: ED Visits by Fiscal Year
# -----------------------------
visits_year = df.groupby("fiscal_year")["ed_visits"].sum()

plt.rcParams.update({
    "figure.figsize": (10, 5),
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10
})

fig, ax = plt.subplots()
visits_year.plot(ax=ax, marker="o", linestyle="-", color="navy")
ax.set_title("ED Visit Volume Over Time")
ax.set_xlabel("Fiscal Year")
ax.set_ylabel("Visits")
ax.grid(True)

st.pyplot(fig)
