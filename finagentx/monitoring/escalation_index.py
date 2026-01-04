from enum import Enum
from typing import List


class EscalationLevel(str, Enum):
    STABLE = "STABLE"
    WATCH = "WATCH"
    ESCALATING = "ESCALATING"
    CRITICAL = "CRITICAL"


class EscalationIndex:
    """
    Converts decision history into an escalation state.
    Deterministic. Auditable. No ML.
    """

    def compute(self, decisions: List[str]) -> EscalationLevel:
        if not decisions:
            return EscalationLevel.STABLE

        recent = decisions[-3:]

        # Severe repeated failure
        if recent.count("RED") >= 2:
            return EscalationLevel.CRITICAL

        # Mixed deterioration pattern
        if "RED" in recent and "AMBER" in recent:
            return EscalationLevel.ESCALATING

        # Early warning
        if recent.count("AMBER") >= 2:
            return EscalationLevel.WATCH

        return EscalationLevel.STABLE
