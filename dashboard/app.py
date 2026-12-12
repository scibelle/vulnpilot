import streamlit as st
import requests

st.set_page_config(page_title="VulnPilot", layout="wide")
st.title("VulnPilot")
st.caption("Context-aware vulnerability assessment and prioritization")

api_url = st.sidebar.text_input("API URL", "http://localhost:8000/api/v1")
try:
    response = requests.get(f"{api_url}/findings", timeout=5)
    response.raise_for_status()
    findings = response.json()
    c1, c2, c3 = st.columns(3)
    c1.metric("Total findings", len(findings))
    c2.metric("Critical risk", sum(x["risk_score"] >= 80 for x in findings))
    c3.metric("KEV findings", sum(x["in_kev"] for x in findings))
    st.subheader("Prioritized findings")
    st.dataframe(findings, use_container_width=True)
except requests.RequestException:
    st.warning("API indisponível. Inicie o backend e tente novamente.")
