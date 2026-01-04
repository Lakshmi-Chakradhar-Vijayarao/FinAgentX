class AttributionEngine:
    """
    Maps disclosure evidence to governance-relevant drivers.
    """

    def attribute(self, signal):
        factors = []

        for ev in signal.evidence:
            if ev.similarity is not None and ev.similarity < 0.4:
                factors.append(
                    f"Deep semantic drift in {ev.section}"
                )

        if not factors:
            factors.append("No material new disclosure drivers detected")

        return factors
