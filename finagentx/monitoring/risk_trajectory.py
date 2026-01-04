from typing import List, Dict


class RiskTrajectoryDecomposer:
    """
    Interprets how disclosure risk is evolving over time.

    IMPORTANT:
    - This class is interpretive ONLY
    - It does NOT influence severity, scores, or policy
    - It exists purely to explain stability vs escalation
    """

    def __init__(self, window: int = 3):
        self.window = window

    def decompose(self, history: List[float]) -> Dict[str, str]:
        if len(history) < self.window:
            return {
                "label": "INSUFFICIENT_HISTORY",
                "interpretation": (
                    "Not enough historical data to infer risk trajectory."
                )
            }

        recent = history[-self.window:]

        deltas = [
            recent[i] - recent[i - 1]
            for i in range(1, len(recent))
        ]

        avg_delta = sum(deltas) / len(deltas)

        if abs(avg_delta) < 0.01:
            label = "STABLE"
            interp = (
                "Disclosure risk remains elevated but shows no "
                "meaningful acceleration or deceleration."
            )
        elif avg_delta > 0:
            label = "ACCELERATING"
            interp = (
                "Recent disclosures show incremental escalation "
                "in semantic risk signals."
            )
        else:
            label = "DECELERATING"
            interp = (
                "Disclosure risk remains high, but recent changes "
                "indicate stabilization or easing."
            )

        return {
            "label": label,
            "interpretation": interp
        }
