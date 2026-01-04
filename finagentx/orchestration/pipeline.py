from pathlib import Path
from typing import List

from finagentx.engines.disclosure_engine import DisclosureChangeEngine
from finagentx.models.risk_model import RiskModel
from finagentx.storage.signal_store import SignalStore
from finagentx.monitoring.risk_memory import RiskMemory
from finagentx.monitoring.expected_baseline import ExpectedDriftBaseline
from finagentx.monitoring.escalation_index import EscalationIndex
from finagentx.policy.policy_engine import PolicyEngine
from finagentx.features.disclosure_features import build_risk_feature_vector
from finagentx.evaluation.metrics import mean_std, z_score
from finagentx.ingestion.snapshot_loader import SnapshotLoader
from finagentx.orchestration.timeline import DocumentTimeline
from finagentx.core.signal import Signal
from finagentx.reporting.executive_summary import write_executive_summary
from finagentx.reporting.llm_explainer import explain_if_escalated


class FinAgentXPipeline:
    """
    Flagship governance intelligence pipeline.
    """

    def __init__(self, signal_store_path: Path, model_path: Path):
        self.disclosure_engine = DisclosureChangeEngine()

        self.risk_model = RiskModel()
        self.risk_model.load(model_path)

        self.signal_store = SignalStore(signal_store_path)
        self.risk_memory = RiskMemory(signal_store_path.parent / "risk_memory")

        self.expected_baseline = ExpectedDriftBaseline()
        self.policy = PolicyEngine()
        self.escalation = EscalationIndex()

        self.artifact_dir = Path("data/artifacts")
        self.artifact_dir.mkdir(parents=True, exist_ok=True)

    def run_entity(self, entity: str, entity_dir: Path) -> List[Signal]:
        loader = SnapshotLoader()
        docs = loader.load_entity_documents(entity_dir)

        if len(docs) < 2:
            return []

        timeline = DocumentTimeline(docs)

        past_abnormal = []
        past_decisions = []
        signals: List[Signal] = []

        for prev_doc, curr_doc in timeline.pairs():
            signal = self.disclosure_engine.build_signal(
                entity=entity,
                prev_doc=prev_doc.text,
                curr_doc=curr_doc.text,
                fiscal_year=curr_doc.fiscal_year,
                period_type=curr_doc.period_type,
            )

            features = build_risk_feature_vector(signal)
            signal.risk_score = float(self.risk_model.predict(features))

            signal.expected_drift = self.expected_baseline.expected(
                signal.period_type
            )
            signal.abnormal_drift = signal.risk_score - signal.expected_drift

            if len(past_abnormal) >= 4:
                mean, std = mean_std(past_abnormal)
                signal.abnormal_z = z_score(
                    signal.abnormal_drift, mean, std
                )
            else:
                signal.abnormal_z = 0.0

            signal.decision_band = self.policy.decide(
                signal.abnormal_drift,
                signal.abnormal_z,
            )

            past_abnormal.append(signal.abnormal_drift)
            past_decisions.append(signal.decision_band)

            signal.escalation_level = self.escalation.compute(past_decisions)

            self.risk_memory.append(
                entity, {"risk_score": signal.risk_score}
            )
            self.signal_store.save(signal)

            signals.append(signal)

        # ───────── Phase-3 artifacts ─────────
        write_executive_summary(entity, signals)
        explain_if_escalated(entity, signals)

        return signals
