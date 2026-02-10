import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from utils.data_loader import load_recent

# -----------------------------
# Load data
# -----------------------------
df = load_recent()

# Ensure ed_visits is numeric
df["ed_visits"] = pd.to_numeric(df["ed_visits"], errors="coerce")

# -----------------------------
# Page header
# -----------------------------
st.header("Demographic Patterns")

# -----------------------------
# Clean age_group
# -----------------------------
df = df.dropna(subset=["age_group", "sex"])
df["age_group"] = df["age_group"].astype(str)
df["sex"] = df["sex"].astype(str)

# Only keep Male and Female
df = df[df["sex"].isin(["Male", "Female"])]

# -----------------------------
# Age group selection
# -----------------------------
age_group = st.selectbox(
    "Select Age Group",
    sorted(df["age_group"].unique())
)

filtered = df[df["age_group"] == age_group]

# -----------------------------
# Plot ED visits by sex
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
    data=filtered,
    x="sex",
    y="ed_visits",
    ax=ax,
    ci=None,
    palette="pastel"
)

ax.set_title(f"ED Visits by Sex ({age_group})")
ax.set_ylabel("ED Visits")
ax.set_xlabel("Sex")
ax.grid(axis="y", linestyle="--", alpha=0.7)

st.pyplot(fig)
