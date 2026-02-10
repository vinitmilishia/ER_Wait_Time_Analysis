import streamlit as st

def province_filter(df):
    if "province" not in df.columns:
        return df

    provinces = sorted(df["province"].dropna().unique())

    selected = st.multiselect(
        "Select Province(s)",
        provinces,
        default=provinces
    )

    return df[df["province"].isin(selected)]

def filter_by_date(df, start_date, end_date):
    return df[(df["date"] >= start_date) & (df["date"] <= end_date)]
