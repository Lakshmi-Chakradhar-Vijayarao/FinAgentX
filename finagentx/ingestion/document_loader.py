from pathlib import Path
from datetime import datetime


class Document:
    def __init__(self, entity, doc_type, period, text):
        self.entity = entity
        self.doc_type = doc_type
        self.period = period
        self.text = text
        self.ingested_at = datetime.utcnow().isoformat()


class DocumentLoader:
    def load(self, path: Path) -> Document:
        return Document(
            entity=path.parts[-3],
            doc_type=path.parts[-2],
            period=path.parts[-1],
            text=path.read_text(errors="ignore")
        )

    def load_entity_documents(self, entity_dir: Path):
        docs = []
        for doc_type_dir in entity_dir.iterdir():
            if not doc_type_dir.is_dir():
                continue
            for period_dir in doc_type_dir.iterdir():
                if not period_dir.is_dir():
                    continue
                filing = period_dir / "full-submission.txt"
                if filing.exists():
                    docs.append(self.load(filing))

        # sort by period lexicographically (SEC accession numbers are time-ordered)
        return sorted(docs, key=lambda d: d.period)
