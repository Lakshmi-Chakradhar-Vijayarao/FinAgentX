import numpy as np
from typing import List


# ------------------------------
# Statistical helpers (CANONICAL)
# ------------------------------
def mean_std(values: List[float]) -> tuple[float, float]:
    if not values:
        return 0.0, 1.0

    mean = float(np.mean(values))
    std = float(np.std(values))

    # Guardrail: never allow zero std
    if std == 0.0:
        std = 1.0

    return mean, std


def z_score(value: float, mean: float, std: float) -> float:
    return (value - mean) / std


# ------------------------------
# Evaluation metrics
# ------------------------------
def decision_distribution(signals: List[dict]) -> dict:
    counts = {"GREEN": 0, "AMBER": 0, "RED": 0}

    for s in signals:
        band = s.get("decision_band")
        if band in counts:
            counts[band] += 1

    return counts


def volatility_separation(signals: List[dict]) -> float:
    q = [s["abnormal_drift"] for s in signals if s["period_type"] == "Q"]
    k = [s["abnormal_drift"] for s in signals if s["period_type"] == "K"]

    if not q or not k:
        return 0.0

    return abs(np.mean(q) - np.mean(k))


def governance_entropy(signals: List[dict]) -> float:
    counts = decision_distribution(signals)
    total = sum(counts.values())

    if total == 0:
        return 0.0

    entropy = 0.0
    for c in counts.values():
        if c == 0:
            continue
        p = c / total
        entropy -= p * np.log2(p)

    return entropy
