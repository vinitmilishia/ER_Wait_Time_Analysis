import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from utils.data_loader import load_recent

# -----------------------------
# Page header
# -----------------------------
st.header("ER Congestion Drivers")

# -----------------------------
# Load data safely
# -----------------------------
df = load_recent()

# Ensure 'ed_visits' column is numeric and drop invalid rows
df["ed_visits"] = pd.to_numeric(df["ed_visits"], errors="coerce")
df = df.dropna(subset=["ed_visits", "main_problem"])

# -----------------------------
# Compute top 10 main problems by ED visits
# -----------------------------
top_problems = (
    df.groupby("main_problem")["ed_visits"]
    .sum()
    .sort_values(ascending=True)  # ascending=True for horizontal bar chart
    .tail(10)  # top 10
)

# -----------------------------
# Plot horizontal bar chart
# -----------------------------
plt.rcParams.update({
    "figure.figsize": (10, 5),
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10
})

fig, ax = plt.subplots()
top_problems.plot(kind="barh", ax=ax, color="steelblue")
ax.set_title("Top 10 Main Problems by ED Visits")
ax.set_xlabel("ED Visits")
ax.set_ylabel("Main Problem")
ax.grid(axis="x", linestyle="--", alpha=0.7)

st.pyplot(fig)
