import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(page_title="Patient Flow Bottlenecks", layout="wide")
st.title("Patient Flow Bottlenecks")
st.caption("High-impact ED main problems driving congestion")

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv("data/cleaned/recent_cleaned.csv")

# -----------------------------
# Filter NACRS Table 3 or similar
# -----------------------------
problems = df[df["data_source_table"].str.contains("Table 3", na=False)].copy()

# -----------------------------
# Convert numeric columns safely
# -----------------------------
problems["admission_rate"] = pd.to_numeric(problems["admission_rate"], errors="coerce").fillna(0)
problems["p90_los_hours"] = pd.to_numeric(problems["p90_los_hours"], errors="coerce").fillna(0)
problems["ed_visits"] = pd.to_numeric(problems["ed_visits"], errors="coerce").fillna(1)

# -----------------------------
# Check if data exists
# -----------------------------
if problems.empty:
    st.warning("No Table 3 data available for plotting.")
else:
    # -----------------------------
    # Bubble chart
    # -----------------------------
    fig = px.scatter(
        problems,
        x="admission_rate",
        y="p90_los_hours",
        size="ed_visits",
        hover_name="main_problem",
        labels={
            "admission_rate": "Admission Rate",
            "p90_los_hours": "90th Percentile LOS (hrs)",
            "ed_visits": "ED Visits"
        },
        size_max=60,
    )

    fig.update_layout(
        height=500,
        xaxis_tickformat=".0%",
        title="Admission Rate vs 90th Percentile LOS"
    )

    st.plotly_chart(fig, use_container_width=True)

    # -----------------------------
    # Notes / explanation
    # -----------------------------
    st.markdown(
        """
**How to read this chart**
- Top-right quadrant = worst bottlenecks  
- Larger bubbles = higher system impact  
- Ideal targets for process improvement or fast-track protocols  
"""
    )
