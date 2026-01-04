from pathlib import Path
from finagentx.orchestration.pipeline import FinAgentXPipeline

INPUT_BASE = Path("data/inputs")
SIGNAL_STORE = Path("data/signals")
MODEL_PATH = Path("data/metadata/risk_model.joblib")


def main():
    pipeline = FinAgentXPipeline(
        signal_store_path=SIGNAL_STORE,
        model_path=MODEL_PATH,
    )

    for entity_dir in INPUT_BASE.iterdir():
        if not entity_dir.is_dir():
            continue

        entity = entity_dir.name
        print(f"\n=== {entity} ===")

        signals = pipeline.run_entity(entity, entity_dir)

        for s in signals:
            print(
                {
                    "entity": s.entity,
                    "year": s.fiscal_year,
                    "period": s.period_type,
                    "risk": round(s.risk_score, 3),
                    "expected": s.expected_drift,
                    "abnormal": round(s.abnormal_drift, 3),
                    "z_score": None if s.abnormal_z is None else round(s.abnormal_z, 3),
                    "decision": s.decision_band,
                }
            )


if __name__ == "__main__":
    main()
