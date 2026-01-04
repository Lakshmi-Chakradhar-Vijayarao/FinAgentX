# finagentx/monitoring/severity_context.py

class SeverityContextEngine:
    """
    Separates structural posture from abnormal change.
    """

    def classify(self, signal, history):
        if not history:
            return "UNKNOWN", "UNKNOWN"

        past = [h["severity"] for h in history if "severity" in h]

        if past.count("HIGH") >= 3:
            structural = "ELEVATED"
        elif past.count("HIGH") >= 1:
            structural = "MODERATE"
        else:
            structural = "LOW"

        if signal.abnormal_drift is None:
            change = "UNKNOWN"
        elif signal.abnormal_drift > 0.1:
            change = "INCREASING"
        elif signal.abnormal_drift < -0.1:
            change = "DECREASING"
        else:
            change = "NORMAL"

        return structural, change
