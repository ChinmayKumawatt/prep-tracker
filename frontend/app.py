import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API = "https://prep-tracker-33jj.onrender.com"

st.markdown("""
<style>

.stApp {
background-color: #0f172a;
color: white;
}

[data-testid="stSidebar"] {
background-color: #020617;
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="Prep Tracker",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Preparation Dashboard")

st.markdown("Track your internship preparation progress")

res = requests.get(f"{API}/logs")
logs = res.json()

if logs:

    df = pd.DataFrame(logs)

    total_dsa = df["dsa_problems"].sum()
    total_ml = df["ml_hours"].sum()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total DSA Solved", total_dsa)

    with col2:
        st.metric("Total ML Hours", total_ml)

    with col3:
        st.metric("Days Logged", len(df))

    st.divider()

    st.subheader("Daily DSA Progress")

    fig = px.line(df, x="date", y="dsa_problems", markers=True)

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("ML Learning Hours")

    fig2 = px.bar(df, x="date", y="ml_hours")

    st.plotly_chart(fig2, use_container_width=True)

else:

    st.info("No logs yet. Add one from the Logs page.")