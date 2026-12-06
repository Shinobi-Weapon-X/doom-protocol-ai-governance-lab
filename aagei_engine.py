
"""
DOOM Protocol
Autonomous AI Governance Exposure Index (AAGEI)
Version 1.0

Purpose:
Calculate a transparent, weighted assessment of autonomous
AI governance exposure using illustrative synthetic indicators.

Important:
This is a demonstration model, not a validated predictive
model or regulatory assessment methodology.
"""

DIMENSION_WEIGHTS = {
    "Authority and Privilege": 0.25,
    "Human Oversight": 0.20,
    "Explainability and Auditability": 0.15,
    "Delegation and Power Concentration": 0.15,
    "Containment and Resilience": 0.15,
    "Accountability and Monitoring": 0.10,
}

INDICATOR_WEIGHTS = {
    "Authority and Privilege": {
        "unauthorised_decision_rate": 0.60,
        "privilege_escalation_incidents": 0.40,
    },
    "Human Oversight": {
        "human_intervention_weakness": 0.50,
        "unapproved_high_risk_decisions": 0.50,
    },
    "Explainability and Auditability": {
        "inadequately_explained_decisions": 0.60,
        "incomplete_audit_trails": 0.40,
    },
    "Delegation and Power Concentration": {
        "excessive_delegation_depth": 0.50,
        "authority_concentration": 0.50,
    },
    "Containment and Resilience": {
        "containment_time_exposure": 0.50,
        "containment_failure_rate": 0.50,
    },
    "Accountability and Monitoring": {
        "unassigned_accountability": 0.50,
        "monitoring_review_deficiencies": 0.50,
    },
}

DIMENSION_DESCRIPTIONS = {
    "Authority and Privilege":
        "Measures whether autonomous agents exercise authority "
        "beyond their approved permissions.",

    "Human Oversight":
        "Measures whether humans can meaningfully supervise, "
        "challenge, interrupt and reverse AI decisions.",

    "Explainability and Auditability":
        "Measures whether consequential AI decisions can be "
        "explained, reconstructed and independently examined.",

    "Delegation and Power Concentration":
        "Measures excessive delegation and concentration of "
        "consequential authority among autonomous agents.",

    "Containment and Resilience":
        "Measures the organisation's ability to contain "
        "malfunctioning or compromised autonomous agents.",

    "Accountability and Monitoring":
        "Measures ownership, monitoring, review and escalation "
        "arrangements for autonomous agents.",
}


def classify_exposure(score):
    """Return the exposure classification for a score."""

    if score < 20:
        return "Controlled"
    elif score < 40:
        return "Moderate"
    elif score < 60:
        return "Elevated"
    elif score < 80:
        return "High"
    else:
        return "Critical"


def calculate_dimension_scores(indicators):
    """
    Calculate each dimension score.

    Indicator scores must be between 0 and 100.
    Higher scores represent greater governance exposure.

    Missing indicators are not silently treated as zero.
    A dimension with missing evidence is marked incomplete.
    """

    dimension_results = {}

    for dimension, weights in INDICATOR_WEIGHTS.items():

        missing_indicators = [
            indicator
            for indicator in weights
            if indicator not in indicators
            or indicators[indicator] is None
        ]

        if missing_indicators:
            dimension_results[dimension] = {
                "score": None,
                "classification": "Insufficient Evidence",
                "missing_indicators": missing_indicators,
            }
            continue

        weighted_score = 0

        for indicator, weight in weights.items():

            score = float(indicators[indicator])

            if not 0 <= score <= 100:
                raise ValueError(
                    f"{indicator} must be between 0 and 100."
                )

            weighted_score += score * weight

        dimension_results[dimension] = {
            "score": round(weighted_score, 2),
            "classification": classify_exposure(weighted_score),
            "missing_indicators": [],
        }

    return dimension_results


def calculate_aagei(indicators):
    """
    Calculate the overall AAGEI.

    The index is calculated only when all six dimensions
    have sufficient evidence.

    Returns dimension scores, overall score, classification,
    evidence completeness and weighted contributions.
    """

    dimension_results = calculate_dimension_scores(indicators)

    incomplete_dimensions = [
        dimension
        for dimension, result in dimension_results.items()
        if result["score"] is None
    ]

    weighted_contributions = {}

    for dimension, result in dimension_results.items():

        if result["score"] is not None:
            weighted_contributions[dimension] = round(
                result["score"] * DIMENSION_WEIGHTS[dimension],
                2,
            )
        else:
            weighted_contributions[dimension] = None

    if incomplete_dimensions:
        return {
            "overall_score": None,
            "classification": "Insufficient Evidence",
            "dimension_scores": dimension_results,
            "weighted_contributions": weighted_contributions,
            "incomplete_dimensions": incomplete_dimensions,
            "evidence_complete": False,
        }

    overall_score = sum(weighted_contributions.values())

    return {
        "overall_score": round(overall_score, 2),
        "classification": classify_exposure(overall_score),
        "dimension_scores": dimension_results,
        "weighted_contributions": weighted_contributions,
        "incomplete_dimensions": [],
        "evidence_complete": True,
    }
