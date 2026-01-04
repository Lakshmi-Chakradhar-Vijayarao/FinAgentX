def escalation_index(signal) -> float:
    """
    Governance Escalation Index (0–1).
    Used ONLY for explanation + executive reporting.
    """

    score = 0.0

    if signal.decision_band == "RED":
        score += 0.6
    elif signal.decision_band == "AMBER":
        score += 0.3

    if signal.abnormal_z is not None:
        score += min(0.4, abs(signal.abnormal_z) / 3.0)

    return min(1.0, score)
