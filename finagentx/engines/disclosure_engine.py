import numpy as np
from typing import List

from finagentx.models.embeddings import EmbeddingModel
from finagentx.features.section_parser import SectionParser
from finagentx.core.signal import Signal, Evidence


# ---------------------------------------------------------
# Utility: fallback chunking
# ---------------------------------------------------------
def chunk_text(text: str, chunk_size: int = 500) -> List[str]:
    words = text.split()
    return [
        " ".join(words[i:i + chunk_size])
        for i in range(0, len(words), chunk_size)
        if len(words[i:i + chunk_size]) > 50
    ]


# ---------------------------------------------------------
# Engine
# ---------------------------------------------------------
class DisclosureChangeEngine:
    """
    FACT extractor.

    Responsibilities:
    - Detect semantic drift
    - Construct evidence
    - Populate feature attributes

    Explicitly does NOT:
    - Make decisions
    - Apply thresholds
    - Use memory
    """

    def __init__(self, drift_threshold: float = 0.85):
        self.embedder = EmbeddingModel()
        self.parser = SectionParser()
        self.drift_threshold = drift_threshold

    def build_signal(
        self,
        entity: str,
        prev_doc: str,
        curr_doc: str,
        fiscal_year: int,
        period_type: str,
    ) -> Signal:

        prev_sections = self.parser.parse(prev_doc)
        curr_sections = self.parser.parse(curr_doc)

        evidence: List[Evidence] = []
        similarities: List[float] = []
        length_deltas: List[float] = []
        keyword_hits = 0

        # ---------------- Section-based comparison ----------------
        if prev_sections and curr_sections:
            for section, curr_text in curr_sections.items():
                prev_text = prev_sections.get(section)

                if not prev_text:
                    evidence.append(
                        Evidence(section, "NEW_SECTION", None)
                    )
                    keyword_hits += curr_text.lower().count("risk")
                    continue

                emb = self.embedder.encode([prev_text, curr_text])
                sim = float(np.dot(emb[0], emb[1]))

                similarities.append(sim)
                length_deltas.append(len(curr_text) - len(prev_text))
                keyword_hits += curr_text.lower().count("risk")

                if sim < self.drift_threshold:
                    evidence.append(
                        Evidence(section, "SEMANTIC_DRIFT", sim)
                    )

        # ---------------- Chunk fallback ----------------
        else:
            prev_chunks = chunk_text(prev_doc)
            curr_chunks = chunk_text(curr_doc)

            if prev_chunks and curr_chunks:
                n = min(len(prev_chunks), len(curr_chunks))
                emb = self.embedder.encode(
                    prev_chunks[:n] + curr_chunks[:n]
                )

                for i in range(n):
                    sim = float(np.dot(emb[i], emb[i + n]))
                    similarities.append(sim)

                length_deltas.append(len(curr_doc) - len(prev_doc))
                keyword_hits = curr_doc.lower().count("risk")

                if similarities and min(similarities) < self.drift_threshold:
                    evidence.append(
                        Evidence(
                            "DOCUMENT",
                            "SEMANTIC_TAIL_DRIFT",
                            float(min(similarities)),
                        )
                    )

        # ---------------- Severity (deterministic & auditable) ----------------
        if not evidence:
            severity = "LOW"
        elif len(evidence) >= 2:
            severity = "HIGH"
        else:
            severity = "MEDIUM"

        # ---------------- Confidence (bounded) ----------------
        confidence = min(1.0, 0.3 + 0.2 * len(evidence))

        signal = Signal(
            entity=entity,
            fiscal_year=fiscal_year,
            period_type=period_type,
            severity=severity,
            confidence=confidence,
            evidence=evidence,
        )

        # ---------------- Feature attributes ----------------
        signal.num_sections_compared = len(similarities)
        signal.avg_similarity = (
            float(np.mean(similarities)) if similarities else 1.0
        )
        signal.min_similarity = (
            float(np.min(similarities)) if similarities else 1.0
        )
        signal.avg_length_delta = (
            float(np.mean(length_deltas)) if length_deltas else 0.0
        )
        signal.risk_keyword_hits = keyword_hits

        return signal
