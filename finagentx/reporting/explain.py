from finagentx.reporting.risk_drivers import infer_risk_drivers


def explain(signal) -> str:
    """
    Full governance explanation.
    Used for audit trails, regulators, and executive review.
    """

    drivers = infer_risk_drivers(signal)

    escalation = getattr(signal, "escalation_level", "STABLE")
    z = getattr(signal, "abnormal_z", 0.0)

    return f"""
GOVERNANCE SUMMARY
==================
Entity: {signal.entity}
Fiscal Period: {signal.fiscal_year} ({signal.period_type})

Decision Band: {signal.decision_band}
Escalation Level: {escalation}

RISK METRICS
============
Risk Score: {signal.risk_score:.3f}
Expected Baseline: {signal.expected_drift:.3f}
Abnormal Drift: {signal.abnormal_drift:.3f}
Statistical Z-Score: {z:.2f}

DISCLOSURE ATTRIBUTION
=====================
{chr(10).join(f"- {d}" for d in drivers)}

INTERPRETATION
==============
The governance posture reflects disclosure-driven risk dynamics
observed across reporting periods. Decisions are derived from
comparative abnormality and persistence rather than absolute values.

IMPORTANT NOTE
==============
FinAgentX does not forecast outcomes or financial performance.
It explains disclosure behavior and governance posture with
full auditability and reproducibility.
"""
