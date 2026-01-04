from pydantic import BaseModel
from typing import Optional, List


class RiskRequest(BaseModel):
    entity: str
    previous_document: str
    current_document: str


class RiskResponse(BaseModel):
    entity: str
    risk_score: float
    severity: str
    decision_band: str
    trend: str
    regime: str
    peer_percentile: Optional[float]
    explanation: str
