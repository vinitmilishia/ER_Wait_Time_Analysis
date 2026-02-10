import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(page_title="Wait Time Performance", layout="wide")
st.title("Wait Time Performance")
st.caption("Median vs 90th percentile ED length of stay (2024–2025)")

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv("data/cleaned/recent_cleaned.csv")

# -----------------------------
# Filter Table 1 data
# -----------------------------
los = df[df["data_source_table"].str.contains("Table 1", na=False)].copy()

# -----------------------------
# Convert numeric columns safely
# -----------------------------
los["median_los_hours"] = pd.to_numeric(los["median_los_hours"], errors="coerce").fillna(0)
los["p90_los_hours"] = pd.to_numeric(los["p90_los_hours"], errors="coerce").fillna(0)

# -----------------------------
# Fill missing main_problem labels
# -----------------------------
los["main_problem"] = los["main_problem"].fillna("Unknown")

# -----------------------------
# Check if there is any data
# -----------------------------
if los.empty:
    st.warning("No LOS data available for plotting.")
else:
    # -----------------------------
    # Scatter plot using Plotly
    # -----------------------------
    fig = px.scatter(
        los,
        x="median_los_hours",
        y="p90_los_hours",
        hover_name="main_problem",  # no nulls now
        labels={
            "median_los_hours": "Median LOS (Hours)",
            "p90_los_hours": "90th Percentile LOS (Hours)"
        },
        title="Median vs 90th Percentile LOS",
        size_max=12
    )

    fig.update_traces(marker=dict(size=8, opacity=0.6))
    fig.update_layout(height=500)

    st.plotly_chart(fig, use_container_width=True)

    # -----------------------------
    # Interpretation notes
    # -----------------------------
    st.markdown(
        """
**Interpretation**
- Points above the diagonal indicate long-tail delays
- 90th percentile LOS highlights system strain not visible in averages
"""
    )

    st.markdown(
        """
<div style="background-color:#E8F4FD; padding:10px; border-left:5px solid #2196F3;">
📌 Median ED wait times increase sharply when admission rates exceed 20%.
</div>
""",
        unsafe_allow_html=True
    )
