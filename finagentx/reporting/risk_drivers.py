from typing import List
from finagentx.core.signal import Signal


def infer_risk_drivers(signal: Signal) -> List[str]:
    drivers = []

    if signal.min_similarity < 0.4:
        drivers.append("TAIL_SEMANTIC_SHIFT")

    if signal.avg_length_delta > 200:
        drivers.append("DISCLOSURE_EXPANSION")

    if abs(signal.abnormal_drift) < 0.05:
        drivers.append("RISK_STABILIZATION")

    if signal.abnormal_z >= 1.5:
        drivers.append("STATISTICAL_ESCALATION")

    return drivers or ["NO_MATERIAL_DRIVER"]
