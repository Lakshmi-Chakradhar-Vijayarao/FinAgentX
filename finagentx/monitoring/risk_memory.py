from pathlib import Path
import csv


class RiskMemory:
    def __init__(self, storage_path: Path):
        self.storage_path = storage_path
        self.storage_path.mkdir(parents=True, exist_ok=True)

    def _file(self, entity: str) -> Path:
        return self.storage_path / f"{entity}.csv"

    def append(self, entity: str, record: dict):
        file = self._file(entity)
        write_header = not file.exists()

        with open(file, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=record.keys())
            if write_header:
                writer.writeheader()
            writer.writerow(record)

    def history(self, entity: str):
        file = self._file(entity)
        if not file.exists():
            return []

        with open(file) as f:
            reader = csv.DictReader(f)
            return list(reader)

    def compute_delta(self, entity: str, current: float):
        hist = self.history(entity)
        if not hist:
            return None
        return current - float(hist[-1]["risk_score"])

    def trend(self, entity: str):
        hist = self.history(entity)
        if len(hist) < 2:
            return "INSUFFICIENT_DATA"
        return (
            "UPWARD"
            if float(hist[-1]["risk_score"]) > float(hist[-2]["risk_score"])
            else "DOWNWARD"
        )

    def regime(self, entity: str):
        hist = self.history(entity)
        if not hist:
            return "UNKNOWN"
        avg = sum(float(h["risk_score"]) for h in hist) / len(hist)
        return "ELEVATED" if avg > 0.7 else "NORMAL"
