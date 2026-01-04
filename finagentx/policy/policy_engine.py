class PolicyEngine:
    """
    Escalation-aware governance policy.
    """

    def decide(self, abnormal: float, z_score: float | None) -> str:
        # Below expected behavior
        if abnormal < 0:
            return "GREEN"

        # Early-stage uncertainty
        if z_score is None or z_score == 0.0:
            return "AMBER"

        # Strong statistical escalation
        if z_score >= 2.0:
            return "RED"

        # Mild escalation
        if z_score >= 1.0:
            return "AMBER"

        return "GREEN"
