from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Evidence:
    section: str
    change_type: str
    similarity: Optional[float]


@dataclass
class Signal:
    entity: str
    fiscal_year: int
    period_type: str
    severity: str
    confidence: float
    evidence: List[Evidence]

    # --- Risk outputs ---
    risk_score: Optional[float] = None
    expected_drift: Optional[float] = None
    abnormal_drift: Optional[float] = None
    abnormal_z: Optional[float] = None
    decision_band: Optional[str] = None

    # --- Feature attributes ---
    num_sections_compared: int = 0
    avg_similarity: float = 1.0
    min_similarity: float = 1.0
    avg_length_delta: float = 0.0
    risk_keyword_hits: int = 0

    def to_dict(self) -> dict:
        return {
            "entity": self.entity,
            "fiscal_year": self.fiscal_year,
            "period_type": self.period_type,
            "severity": self.severity,
            "confidence": self.confidence,
            "risk_score": self.risk_score,
            "expected_drift": self.expected_drift,
            "abnormal_drift": self.abnormal_drift,
            "abnormal_z": self.abnormal_z,
            "decision_band": self.decision_band,
        }
