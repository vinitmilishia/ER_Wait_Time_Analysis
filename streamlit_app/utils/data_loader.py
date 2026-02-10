import pandas as pd

# -----------------------------
# Historical Data Loader
# -----------------------------
def load_historical():
    df = pd.read_csv("data/cleaned/historical_cleaned.csv")

    # Numeric columns to clean
    numeric_cols = ["ed_visits", "avg_los_hours"]

    for col in numeric_cols:
        if col in df.columns:
            # Convert to numeric, coerce invalid entries to NaN
            df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", "", regex=False), errors="coerce")

    return df


# -----------------------------
# Recent Data Loader
# -----------------------------
def load_recent():
    df = pd.read_csv("data/cleaned/recent_cleaned.csv")

    numeric_cols = ["ed_visits", "median_los_hours", "p90_los_hours", "admission_rate"]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", "", regex=False), errors="coerce")

    return df
