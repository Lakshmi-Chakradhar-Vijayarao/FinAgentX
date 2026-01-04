import csv
from pathlib import Path


class PeerRiskContext:
    def __init__(self, root: Path):
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)

    def percentile(self, sector: str, score: float) -> float:
        path = self.root / f"{sector}.csv"
        if not path.exists():
            return 0.5

        with open(path) as f:
            scores = [float(r["risk_score"]) for r in csv.DictReader(f)]

        if not scores:
            return 0.5

        return round(sum(s < score for s in scores) / len(scores), 3)
