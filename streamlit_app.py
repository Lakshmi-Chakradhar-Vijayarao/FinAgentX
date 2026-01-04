import streamlit as st
from pathlib import Path
from finagentx.orchestration.pipeline import FinAgentXPipeline

PIPELINE = FinAgentXPipeline(
    Path("data/artifacts/signals"),
    Path("data/metadata/risk_model.joblib")
)

st.title("FinAgentX — Disclosure Risk Intelligence")

entity = st.text_input("Entity (e.g. JPM)", "JPM")
prev_doc = st.text_area("Previous Disclosure")
curr_doc = st.text_area("Current Disclosure")

if st.button("Analyze"):
    signal = PIPELINE.run(entity, prev_doc, curr_doc)
    st.json(signal.to_dict())
