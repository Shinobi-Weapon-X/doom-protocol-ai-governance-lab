
from aagei_engine import calculate_aagei


# Test 1: Complete synthetic governance assessment

sample_indicators = {
    "unauthorised_decision_rate": 80,
    "privilege_escalation_incidents": 80,

    "human_intervention_weakness": 65,
    "unapproved_high_risk_decisions": 65,

    "inadequately_explained_decisions": 50,
    "incomplete_audit_trails": 50,

    "excessive_delegation_depth": 70,
    "authority_concentration": 70,

    "containment_time_exposure": 40,
    "containment_failure_rate": 40,

    "unassigned_accountability": 60,
    "monitoring_review_deficiencies": 60,
}

result = calculate_aagei(sample_indicators)

print("DOOM PROTOCOL - AAGEI TEST")
print("--------------------------")
print("Overall Score:", result["overall_score"])
print("Classification:", result["classification"])
print("Evidence Complete:", result["evidence_complete"])

print("\nDimension Scores:")

for dimension, details in result["dimension_scores"].items():
    print(dimension, details["score"])

print("\nWeighted Contributions:")

for dimension, contribution in result["weighted_contributions"].items():
    print(dimension, contribution)


# Test 2: Missing evidence

incomplete_indicators = sample_indicators.copy()
incomplete_indicators.pop("containment_failure_rate")

incomplete_result = calculate_aagei(incomplete_indicators)

print("\nMISSING EVIDENCE TEST")
print("---------------------")
print("Overall Score:", incomplete_result["overall_score"])
print("Classification:", incomplete_result["classification"])
print("Evidence Complete:", incomplete_result["evidence_complete"])
