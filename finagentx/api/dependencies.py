from pathlib import Path
from finagentx.orchestration.pipeline import FinAgentXPipeline

PIPELINE = FinAgentXPipeline(
    signal_store_path=Path("data/artifacts/signals"),
    model_path=Path("data/metadata/risk_model.joblib")
)

def get_pipeline():
    return PIPELI