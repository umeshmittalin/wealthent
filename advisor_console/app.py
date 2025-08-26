import streamlit as st
import requests, os, pandas as pd

st.set_page_config(page_title="Advisor Console", page_icon="🧭")
st.title("WealthGPT Advisor Console 🧭")
api = st.text_input("Backend API base URL", value="http://localhost:8000")
token = st.text_input("JWT (paste)", type="password")

if st.button("Load Clients"):
    r = requests.get(f"{api}/clients/", headers={"Authorization": f"Bearer {token}"})
    if r.ok:
        st.dataframe(pd.DataFrame(r.json()))
    else:
        st.error(r.text)

st.markdown("---")
st.subheader("Create & Submit Recommendation")
client_id = st.number_input("Client ID", min_value=1, value=1)
col1, col2 = st.columns(2)
with col1:
    if st.button("Create Draft"):
        r = requests.post(f"{api}/reco/create", params={"client_id": client_id}, headers={"Authorization": f"Bearer {token}"})
        st.write(r.json())
with col2:
    rec_id = st.number_input("Recommendation ID", min_value=1, value=1)
    if st.button("Submit for Review"):
        r = requests.post(f"{api}/reco/{rec_id}/submit", headers={"Authorization": f"Bearer {token}"})
        st.write(r.json())
st.caption("Approval endpoint is restricted to Compliance/Supervisor roles.")
