from pathlib import Path
import json
from typing import List
from finagentx.core.signal import Signal


class SignalStore:
    def __init__(self, base_path: Path):
        self.base_path = base_path
        self.base_path.mkdir(parents=True, exist_ok=True)

    def _file(self, entity: str) -> Path:
        return self.base_path / f"{entity}.jsonl"

    def save(self, signal: Signal) -> None:
        with open(self._file(signal.entity), "a") as f:
            f.write(json.dumps(signal.to_dict()) + "\n")

    def load_all(self, entity: str) -> List[dict]:
        file = self._file(entity)
        if not file.exists():
            return []

        with open(file) as f:
            return [json.loads(line) for line in f]
