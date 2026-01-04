from pathlib import Path
from typing import List

from finagentx.core.signal import Signal
from finagentx.monitoring.escalation_index import EscalationLevel
from finagentx.reporting.templates import EXECUTIVE_EXPLANATION_TEMPLATE
from finagentx.reporting.risk_drivers import infer_risk_drivers


OUT_DIR = Path("data/artifacts/llm_explanations")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def explain_if_escalated(entity: str, signals: List[Signal]) -> None:
    """
    Generate governance explanations ONLY when escalation occurs.

    Phase 3 constraints:
    - Template-based only (no LLM calls)
    - Deterministic
    - Triggered strictly by escalation state
    - Formatting owned by template (audit-safe)
    """

    for s in signals:
        # 🔒 SEMANTIC GATING (Enum-safe, audit-safe)
        if s.escalation_level == EscalationLevel.STABLE:
            continue

        drivers = infer_risk_drivers(s)

        # IMPORTANT:
        # Pass RAW values only.
        # Template controls formatting.
        text = EXECUTIVE_EXPLANATION_TEMPLATE.format(
            entity=s.entity,
            year=s.fiscal_year,
            period=s.period_type,
            abnormal=s.abnormal_drift,              # ← float, NOT string
            escalation=s.escalation_level.value,
            drivers="\n".join(f"- {d}" for d in drivers),
        )

        out_file = OUT_DIR / f"{entity}_{s.fiscal_year}_{s.period_type}.txt"
        out_file.write_text(text.strip())
