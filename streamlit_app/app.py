import streamlit as st

with open("assets\style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.set_page_config(
    page_title="ER Wait Time & Patient Flow Analysis",
    layout="wide"
)

st.title("Emergency Room Wait Time & Patient Flow Analysis")
st.markdown(
    """
    This dashboard analyzes Canadian emergency department wait times
    and patient flow using CIHI and NACRS data.
    """
)

st.markdown("Use the navigation menu on the left to explore insights.")

