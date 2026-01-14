import streamlit as st
import json
import os

st.set_page_config(page_title="OT CVE Watcher", layout="wide")
st.title(" OT/ICS Vulnerability Dashboard")


FILE_PATH = os.path.join("output", "cve_results.json")

def load_cve_data():
    if not os.path.exists(FILE_PATH):
        return []
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

cve_data = load_cve_data()

if not cve_data:
    st.warning("No OT vulnerabilities detected yet. Keep the agent running!")
else:
    for cve in cve_data:
        with st.expander(f" {cve['cve_id']} - Severity: {cve['cvss']}"):
            col1, col2 = st.columns([1, 2])
            with col1:
                st.info(f"**Published:** {cve['published_date']}")
            with col2:
                st.error("**AI Insight:**")
                st.write(cve['OT_Risk_Analysis']) # عرض النص مباشرة
            
            st.markdown("**Original Description:**")
            st.caption(cve['description'])

if st.button('Manual Refresh'):
    st.rerun()