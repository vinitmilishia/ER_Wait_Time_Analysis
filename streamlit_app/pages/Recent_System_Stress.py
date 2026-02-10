import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(page_title="Recent System Stress", layout="wide")
st.title("Emergency Department System Stress (2024–2025)")
st.caption("High-level indicators of ED load and congestion")

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv("data/cleaned/recent_cleaned.csv")

# -----------------------------
# KPIs
# -----------------------------
# Safely convert numeric columns, coerce errors to NaN
df["ed_visits"] = pd.to_numeric(df["ed_visits"], errors="coerce")
df["median_los_hours"] = pd.to_numeric(df["median_los_hours"], errors="coerce")
df["p90_los_hours"] = pd.to_numeric(df["p90_los_hours"], errors="coerce")
df["admission_rate"] = pd.to_numeric(df["admission_rate"], errors="coerce")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total ED Visits", f"{int(df['ed_visits'].sum()):,}")
col2.metric("Avg Median LOS (hrs)", f"{df['median_los_hours'].mean():.2f}")
col3.metric("Avg 90th % LOS (hrs)", f"{df['p90_los_hours'].mean():.2f}")
col4.metric("Avg Admission Rate", f"{df['admission_rate'].mean():.0%}")

# -----------------------------
# Monthly ED visits line chart
# -----------------------------
# Handle possible variations in table names
monthly = (
    df[df["data_source_table"].str.contains("Table 2", na=False)]
    .groupby("month")["ed_visits"]
    .sum()
    .reset_index()
)

# Only plot if data exists
if monthly.empty:
    st.warning("No monthly ED visit data available for plotting.")
else:
    # Clean month column for plotting
    monthly["month"] = monthly["month"].astype(str)

    # Plotly line chart with markers and hover
    fig = px.line(
        monthly,
        x="month",
        y="ed_visits",
        markers=True,
        title="Monthly Emergency Department Visits (2024–2025)",
        labels={"month": "Month", "ed_visits": "ED Visits"}
    )

    fig.update_traces(
        line=dict(color="navy", width=2),
        marker=dict(size=8, color="orange"),
        hovertemplate="Month: %{x}<br>ED Visits: %{y:,}<extra></extra>"
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Interpretation notes
# -----------------------------
st.markdown(
    """
**Interpretation**
- Sustained monthly demand with limited relief
- Long-tail waits persist even when median LOS stabilizes
- Admission pressure amplifies congestion during peak months
"""
)

st.markdown(
    """
<div class="insight-box">
📌 Median ED wait times increase sharply when admission rates exceed 20%.
</div>
""",
    unsafe_allow_html=True
)
