from fastapi import FastAPI
from pathlib import Path
from finagentx.orchestration.pipeline import FinAgentXPipeline

app = FastAPI(title="FinAgentX API")

PIPELINE = FinAgentXPipeline(
    Path("data/artifacts/signals"),
    Path("data/metadata/risk_model.joblib")
)

@app.post("/analyze")
def analyze(entity: str, prev_doc: str, curr_doc: str):
    signal = PIPELINE.run(entity, prev_doc, curr_doc)
    return signal.to_dict()
