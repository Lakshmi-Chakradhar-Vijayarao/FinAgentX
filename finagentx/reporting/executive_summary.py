from pathlib import Path
from collections import defaultdict
from typing import List

from finagentx.core.signal import Signal
from finagentx.monitoring.escalation_index import EscalationLevel
from finagentx.reporting.risk_drivers import infer_risk_drivers


OUTPUT_DIR = Path("data/artifacts/executive_summaries")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def write_executive_summary(entity: str, signals: List[Signal]) -> None:
    by_year = defaultdict(list)
    for s in signals:
        by_year[s.fiscal_year].append(s)

    for year, year_signals in by_year.items():
        escalations = [
            s for s in year_signals
            if s.escalation_level != EscalationLevel.STABLE
        ]

        drivers = set()
        for s in escalations:
            drivers.update(infer_risk_drivers(s))

        content = f"""
EXECUTIVE GOVERNANCE SUMMARY
===========================
Entity: {entity}
Fiscal Year: {year}

OVERVIEW
--------
Total filings analyzed: {len(year_signals)}
Escalation events: {len(escalations)}

GOVERNANCE POSTURE
-----------------
Final decision distribution:
{_decision_breakdown(year_signals)}

QUARTER VS ANNUAL CONTRAST
-------------------------
{_quarter_annual_contrast(year_signals)}

KEY RISK DRIVERS
---------------
""" + "\n".join(
            f"- {d}" for d in sorted(drivers or ["NO_MATERIAL_DRIVER"])
        ) + """

DISCLAIMER
----------
This report reflects disclosure-driven governance posture.
It does not predict financial outcomes.
"""

        out_file = OUTPUT_DIR / f"{entity}_{year}.txt"
        out_file.write_text(content.strip())


def _decision_breakdown(signals: List[Signal]) -> str:
    counts = defaultdict(int)
    for s in signals:
        counts[s.decision_band] += 1
    return "\n".join(f"{k}: {v}" for k, v in counts.items())


def _quarter_annual_contrast(signals: List[Signal]) -> str:
    q = [s.abnormal_drift for s in signals if s.period_type == "Q"]
    k = [s.abnormal_drift for s in signals if s.period_type == "K"]

    if not q or not k:
        return "Insufficient data for contrast."

    return (
        f"Avg Q abnormality: {sum(q)/len(q):.3f}, "
        f"Avg K abnormality: {sum(k)/len(k):.3f}"
    )
