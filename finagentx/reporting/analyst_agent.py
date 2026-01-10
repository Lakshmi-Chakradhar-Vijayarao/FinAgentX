# finagentx/reporting/analyst_agent.py

"""
GOVERNANCE ANALYST AGENT — FINAGENTX

Purpose:
- Interpret governance signals
- Identify patterns, trends, and anomalies
- Provide executive-readable insights

Constraints:
- NO decision authority
- NO model inference
- NO escalation control
- Deterministic & auditable

This simulates a GenAI analyst without operational risk.
"""

from collections import defaultdict
from statistics import mean
from typing import List, Dict

from finagentx.core.signal import Signal


class GovernanceAnalyst:
    """
    Analyst that interprets finalized governance signals.
    """

    def analyze(self, signals: List[Signal]) -> Dict[str, str]:
        if not signals:
            return {"summary": "No governance data available."}

        by_year = defaultdict(list)
        for s in signals:
            by_year[s.fiscal_year].append(s)

        insights = {}

        for year, year_signals in by_year.items():
            insights[str(year)] = self._analyze_year(year_signals)

        return insights

    # ──────────────────────────────────────────────

    def _analyze_year(self, signals: List[Signal]) -> str:
        q_abnormal = [s.abnormal_drift for s in signals if s.period_type == "Q"]
        k_abnormal = [s.abnormal_drift for s in signals if s.period_type == "K"]

        decisions = [s.decision_band for s in signals]

        narrative = []

        # Decision posture
        narrative.append(self._decision_posture(decisions))

        # Volatility behavior
        if q_abnormal and k_abnormal:
            narrative.append(self._volatility_contrast(q_abnormal, k_abnormal))

        # Stability signal
        narrative.append(self._stability_assessment(signals))

        return "\n".join(narrative)

    # ──────────────────────────────────────────────

    def _decision_posture(self, decisions: List[str]) -> str:
        counts = defaultdict(int)
        for d in decisions:
            counts[d] += 1

        dominant = max(counts, key=counts.get)

        return (
            f"Governance posture was predominantly {dominant}, "
            f"with {counts[dominant]} out of {len(decisions)} filings."
        )

    def _volatility_contrast(self, q: List[float], k: List[float]) -> str:
        q_mean = mean(q)
        k_mean = mean(k)

        if abs(q_mean - k_mean) < 0.1:
            return (
                "Quarterly and annual disclosures showed consistent risk behavior, "
                "indicating stable reporting patterns."
            )

        direction = "higher" if k_mean > q_mean else "lower"

        return (
            f"Annual disclosures exhibited {direction} abnormality than quarterly filings, "
            "suggesting concentrated governance changes at year-end."
        )

    def _stability_assessment(self, signals: List[Signal]) -> str:
        escalation_states = {s.escalation_level for s in signals}

        if len(escalation_states) == 1:
            return (
                "Governance state remained stable across all disclosures, "
                "with no escalation momentum detected."
            )

        return (
            "Variations in escalation state were observed, indicating periods of "
            "heightened governance attention followed by normalization."
        )
