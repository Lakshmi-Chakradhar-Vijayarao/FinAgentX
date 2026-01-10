# finagentx/reporting/report_renderer.py

from pathlib import Path
from collections import defaultdict
from typing import List

from finagentx.core.signal import Signal


OUTPUT_DIR = Path("data/artifacts/reports")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def render_entity_reports(entity: str, signals: List[Signal]) -> None:
    """
    Render one executive governance report per fiscal year.

    STRICT RESPONSIBILITIES:
    - Rendering only
    - Uses finalized Signal objects
    - No decision logic
    - No inference
    - No mutation
    """

    signals_by_year: dict[int, List[Signal]] = defaultdict(list)
    for s in signals:
        signals_by_year[s.fiscal_year].append(s)

    for year in sorted(signals_by_year):
        _write_year_report(entity, year, signals_by_year[year])


def _write_year_report(entity: str, year: int, signals: List[Signal]) -> None:
    decisions = defaultdict(int)
    escalations = defaultdict(int)
    abnormal_q: List[float] = []
    abnormal_k: List[float] = []

    for s in signals:
        decisions[s.decision_band] += 1
        escalations[s.escalation_level.value] += 1

        if s.period_type == "Q":
            abnormal_q.append(s.abnormal_drift)
        elif s.period_type == "K":
            abnormal_k.append(s.abnormal_drift)

    report = f"""
EXECUTIVE GOVERNANCE REPORT
==========================

Entity: {entity}
Fiscal Year: {year}

SUMMARY
-------
Total disclosures analyzed: {len(signals)}

Decision distribution:
{_format_map(decisions)}

Escalation states observed:
{_format_map(escalations)}

DISCLOSURE BEHAVIOR
------------------
Average abnormal drift (Quarterly): {_avg(abnormal_q)}
Average abnormal drift (Annual): {_avg(abnormal_k)}

INTERPRETATION
--------------
This report reflects disclosure-driven governance posture
derived from statistical deviation relative to historical baselines.

No predictions are made.
No outcomes are inferred.
No recommendations are issued.

SYSTEM GUARANTEES
-----------------
• Deterministic execution
• Policy-bound decisions
• Fully auditable signals
• No runtime interpretation
""".strip()

    out_file = OUTPUT_DIR / f"{entity}_{year}.txt"
    out_file.write_text(report)


def _avg(values: List[float]) -> str:
    if not values:
        return "N/A"
    return f"{sum(values) / len(values):.3f}"


def _format_map(m: dict) -> str:
    if not m:
        return "None"
    return "\n".join(f"- {k}: {v}" for k, v in sorted(m.items()))
