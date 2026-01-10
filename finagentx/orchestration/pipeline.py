# finagentx/orchestration/pipeline.py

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
from finagentx.reporting.report_renderer import render_entity_reports


class FinAgentXPipeline:
    """
    Flagship governance intelligence pipeline.

    DESIGN PRINCIPLES
    -----------------
    • Deterministic execution
    • Layered responsibilities
    • Auditable outputs
    • No runtime interpretation
    • No feedback loops
    """

    def __init__(self, signal_store_path: Path, model_path: Path):
        # ───────── Core engines ─────────
        self.disclosure_engine = DisclosureChangeEngine()

        # ───────── Risk model ─────────
        self.risk_model = RiskModel()
        self.risk_model.load(model_path)

        # ───────── Persistence ─────────
        self.signal_store = SignalStore(signal_store_path)
        self.risk_memory = RiskMemory(signal_store_path.parent / "risk_memory")

        # ───────── Governance logic ─────────
        self.expected_baseline = ExpectedDriftBaseline()
        self.policy = PolicyEngine()
        self.escalation = EscalationIndex()

    def run_entity(self, entity: str, entity_dir: Path) -> List[Signal]:
        """
        Run full governance analysis for a single entity.
        """
        loader = SnapshotLoader()
        docs = loader.load_entity_documents(entity_dir)

        if len(docs) < 2:
            return []

        timeline = DocumentTimeline(docs)

        past_abnormal: List[float] = []
        past_decisions: List[str] = []
        signals: List[Signal] = []

        for prev_doc, curr_doc in timeline.pairs():
            # ───────── 1. Disclosure facts ─────────
            signal = self.disclosure_engine.build_signal(
                entity=entity,
                prev_doc=prev_doc.text,
                curr_doc=curr_doc.text,
                fiscal_year=curr_doc.fiscal_year,
                period_type=curr_doc.period_type,
            )

            # ───────── 2. Risk estimation ─────────
            features = build_risk_feature_vector(signal)
            signal.risk_score = float(self.risk_model.predict(features))

            # ───────── 3. Expected vs observed ─────────
            signal.expected_drift = self.expected_baseline.expected(
                signal.period_type
            )
            signal.abnormal_drift = signal.risk_score - signal.expected_drift

            # ───────── 4. Statistical context ─────────
            if len(past_abnormal) >= 4:
                mean, std = mean_std(past_abnormal)
                signal.abnormal_z = z_score(
                    signal.abnormal_drift, mean, std
                )
            else:
                signal.abnormal_z = 0.0

            # ───────── 5. Governance decision ─────────
            signal.decision_band = self.policy.decide(
                signal.abnormal_drift,
                signal.abnormal_z,
            )

            past_abnormal.append(signal.abnormal_drift)
            past_decisions.append(signal.decision_band)

            # ───────── 6. Escalation state ─────────
            signal.escalation_level = self.escalation.compute(past_decisions)

            # ───────── 7. Persistence ─────────
            self.risk_memory.append(
                entity, {"risk_score": signal.risk_score}
            )
            self.signal_store.save(signal)

            signals.append(signal)

        # ───────── FINAL: Executive reporting ─────────
        render_entity_reports(entity, signals)

        return signals
