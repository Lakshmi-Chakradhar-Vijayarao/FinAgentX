import numpy as np

class ExpectedDriftBaseline:
    """
    Expected disclosure drift statistics.
    Used ONLY for normalization, never decisions.
    """

    BASELINES = {
        "Q": {"mean": 0.30, "std": 0.15},
        "K": {"mean": 0.15, "std": 0.10},
    }

    def expected(self, period_type: str) -> float:
        return self.BASELINES.get(period_type, {"mean": 0.25})["mean"]

    def z_score(self, observed: float, period_type: str) -> float:
        stats = self.BASELINES.get(period_type)
        if not stats:
            return 0.0

        if stats["std"] == 0:
            return 0.0

        return (observed - stats["mean"]) / stats["std"]
