import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

from utils.data_loader import load_historical
from utils.filters import province_filter

# -----------------------------
# Load & filter data
# -----------------------------
df = load_historical()
df = province_filter(df)

if "province" not in df.columns:
    st.info(
        "Province-level filtering is not available for this dataset "
        "due to reporting aggregation in CIHI."
    )

# -----------------------------
# Clean CTAS column
# -----------------------------
df = df.dropna(subset=["ctas_level"])
df["ctas_level"] = df["ctas_level"].astype(str)

# -----------------------------
# Convert LOS column to numeric
# -----------------------------
if "avg_los_hours" in df.columns:
    df["avg_los_hours"] = pd.to_numeric(df["avg_los_hours"], errors="coerce")
else:
    df["avg_los_hours"] = pd.NA

# -----------------------------
# Page header
# -----------------------------
st.header("Patient Flow & Triage Analysis")

# -----------------------------
# CTAS multiselect
# -----------------------------
ctas = st.multiselect(
    "Select CTAS Level(s)",
    options=sorted(df["ctas_level"].unique()),
    default=sorted(df["ctas_level"].unique())
)

filtered = df[df["ctas_level"].isin(ctas)]

# -----------------------------
# Average LOS by CTAS
# -----------------------------
los_ctas = (
    filtered.groupby("ctas_level")["avg_los_hours"]
    .mean()
    .reset_index()
)

# -----------------------------
# Plot
# -----------------------------
plt.rcParams.update({
    "figure.figsize": (8, 5),
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10
})

fig, ax = plt.subplots()
sns.barplot(
    data=los_ctas,
    x="ctas_level",
    y="avg_los_hours",
    ax=ax,
    ci=None,
    palette="pastel"
)

ax.set_title("Average LOS by CTAS Level")
ax.set_xlabel("CTAS Level")
ax.set_ylabel("Hours")
ax.grid(axis="y", linestyle="--", alpha=0.7)

st.caption(
    "Higher CTAS acuity levels are associated with longer stays, "
    "likely due to admission delays and diagnostic complexity."
)

st.pyplot(fig)
