import streamlit as st
import requests
import pandas as pd

API = "http://127.0.0.1:8000"

st.title("Manage Logs")

st.subheader("Add New Log")

date = st.date_input("Date")
dsa = st.number_input("DSA Problems", min_value=0)
topic = st.text_input("DSA Topic")
ml_hours = st.number_input("ML Hours", min_value=0)
project = st.text_input("Project Progress")
notes = st.text_area("Notes")

if st.button("Save Log"):

    data = {
        "date": str(date),
        "dsa_problems": int(dsa),
        "dsa_topic": topic,
        "ml_hours": int(ml_hours),
        "project_progress": project,
        "notes": notes
    }

    requests.post(f"{API}/log", json=data)

    st.success("Log saved!")

st.divider()

st.subheader("Existing Logs")

res = requests.get(f"{API}/logs")

logs = res.json()

if logs:

    df = pd.DataFrame(logs)

    st.dataframe(df)

    log_id = st.number_input("Log ID to Delete", min_value=1)

    if st.button("Delete Log"):

        requests.delete(f"{API}/delete/{log_id}")

        st.success("Log deleted")