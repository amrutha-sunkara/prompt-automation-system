
import pytest

from app.risk_engine import (
    assess_risk,
    get_criticality,
    calculate_risk_score,
    get_risk_level
)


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
