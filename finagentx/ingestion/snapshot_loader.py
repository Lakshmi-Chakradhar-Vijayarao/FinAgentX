from dataclasses import dataclass
from pathlib import Path
from typing import List


@dataclass
class DocumentSnapshot:
    text: str
    period: str
    source_path: Path

    @property
    def fiscal_year(self) -> int:
        return int(self.period.split("_")[0])

    @property
    def period_type(self) -> str:
        if "10-K" in self.period:
            return "K"
        if "10-Q" in self.period:
            return "Q"
        return "UNKNOWN"


class SnapshotLoader:
    def load_entity_documents(self, entity_dir: Path) -> List[DocumentSnapshot]:
        snapshots = []

        for file in sorted(entity_dir.glob("*.txt")):
            text = file.read_text()
            period = file.stem  # e.g. 2021_10-Q

            snapshots.append(
                DocumentSnapshot(
                    text=text,
                    period=period,
                    source_path=file,
                )
            )

        return snapshots
