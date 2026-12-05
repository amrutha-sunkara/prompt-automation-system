import pytest

from app.risk_engine import (
    assess_risk,
    get_criticality,
    calculate_risk_score,
    get_risk_level,
    get_risk_assessment
)


# Existing tests

def test_ecommerce_risk_assessment():
    risks = assess_risk("ecommerce")
    assert isinstance(risks, list)
    assert len(risks) > 0


def test_medical_risk_assessment():
    risks = assess_risk("medical")
    assert isinstance(risks, list)
    assert len(risks) > 0


def test_quantum_risk_assessment():
    risks = assess_risk("quantum")
    assert isinstance(risks, list)
    assert len(risks) > 0


def test_ecommerce_risk_score():
    assert calculate_risk_score("ecommerce") == 2.6


def test_medical_risk_score():
    assert calculate_risk_score("medical") == 3.0


def test_quantum_risk_score():
    assert calculate_risk_score("quantum") == 2.2


def test_risk_levels():
    assert get_risk_level(1.0) == "low"
    assert get_risk_level(2.0) == "medium"
    assert get_risk_level(3.0) == "high"


def test_criticality_values():
    assert get_criticality("ecommerce") is not None
    assert get_criticality("medical") is not None
    assert get_criticality("quantum") is not None


# Additional risk assessment tests

def test_ecommerce_uppercase_input():
    assert assess_risk("ECOMMERCE") == assess_risk("ecommerce")


def test_ecommerce_whitespace_input():
    assert assess_risk("  ecommerce  ") == assess_risk("ecommerce")


def test_unsupported_risk_task():
    with pytest.raises(ValueError):
        assess_risk("banking")


def test_empty_risk_task():
    with pytest.raises(ValueError):
        assess_risk("")


def test_risk_entries_contain_required_fields():
    for task in ["ecommerce", "medical", "quantum"]:
        for risk in assess_risk(task):
            assert "risk" in risk
            assert "severity" in risk
            assert "mitigation" in risk


def test_all_risks_have_mitigation():
    for task in ["ecommerce", "medical", "quantum"]:
        for risk in assess_risk(task):
            assert isinstance(risk["mitigation"], str)
            assert len(risk["mitigation"]) > 0


def test_uppercase_criticality_input():
    assert get_criticality("MEDICAL") == get_criticality("medical")


def test_whitespace_criticality_input():
    assert get_criticality("  ecommerce  ") == get_criticality("ecommerce")


def test_unsupported_criticality_task():
    with pytest.raises(ValueError):
        get_criticality("education")


# Risk level boundary tests

def test_low_risk_boundary():
    assert get_risk_level(1.69) == "low"


def test_medium_risk_lower_boundary():
    assert get_risk_level(1.7) == "medium"


def test_medium_risk_upper_boundary():
    assert get_risk_level(2.39) == "medium"


def test_high_risk_lower_boundary():
    assert get_risk_level(2.4) == "high"


def test_risk_score_below_valid_range():
    with pytest.raises(ValueError):
        get_risk_level(0.9)


def test_risk_score_above_valid_range():
    with pytest.raises(ValueError):
        get_risk_level(3.1)


# Complete risk assessment tests

def test_complete_risk_assessment_structure():
    result = get_risk_assessment("medical")

    assert isinstance(result, dict)
    assert result["task"] == "medical"
    assert isinstance(result["risks"], list)
    assert result["risk_score"] == 3.0
    assert result["risk_level"] == "high"