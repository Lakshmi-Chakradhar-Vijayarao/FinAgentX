from pathlib import Path
from finagentx.orchestration.pipeline import FinAgentXPipeline
from finagentx.reporting.explain import explain

PIPELINE = FinAgentXPipeline(
    signal_store_path=Path("data/artifacts/signals"),
    model_path=Path("data/metadata/risk_model.joblib")
)

BASE = Path("data/fixtures/demo_submission.txt").read_text()

TESTS = {
    "BASELINE": BASE,
    "MODERATE_STRESS": Path("data/fixtures/moderate_stress.txt").read_text(),
    "SEVERE_STRESS": Path("data/fixtures/severe_stress.txt").read_text(),
}

print("\n=== STRESS TEST RESULTS ===")
for name, doc in TESTS.items():
    signal = PIPELINE.run("JPM", BASE, doc)

    print({
        "scenario": name,
        "risk_score": signal.risk_score,
        "severity": signal.severity,
        "decision_band": signal.decision_band,
        "trend": signal.trend,
        "regime": signal.regime,
    })

    print("\n--- Explanation ---")
    print(explain(signal))
    print("=" * 60)
