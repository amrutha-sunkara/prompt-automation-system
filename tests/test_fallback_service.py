
import pytest

from app.fallback_service import (
    get_fallback_response,
    get_quantum_fallback_response,
    handle_ai_failure
)


# Existing tests

def test_ecommerce_fallback():
    result = get_fallback_response("ecommerce")

    assert isinstance(result, dict)
    assert len(result["pros"]) == 5
    assert len(result["cons"]) == 5


def test_medical_fallback():
    result = get_fallback_response("medical")

    assert isinstance(result, dict)
    assert len(result["pros"]) == 5
    assert len(result["cons"]) == 5
    assert result["human_review_required"] is True


def test_quantum_fallback():
    result = get_quantum_fallback_response()

    assert isinstance(result, dict)
    assert len(result["ai"]["advantages"]) == 5
    assert len(result["ai"]["disadvantages"]) == 5
    assert len(result["quantum"]["advantages"]) == 5
    assert len(result["quantum"]["disadvantages"]) == 5


def test_quantum_failure_handler():
    result = handle_ai_failure(
        "quantum",
        Exception("Gemini unavailable")
    )

    assert result["success"] is False
    assert result["source"] == "fallback"
    assert isinstance(result["data"], dict)


def test_ecommerce_failure_handler():
    result = handle_ai_failure(
        "ecommerce",
        Exception("API unavailable")
    )

    assert result["success"] is False
    assert result["source"] == "fallback"
    assert isinstance(result["data"], dict)


# Additional tests

def test_ecommerce_fallback_has_summary():
    result = get_fallback_response("ecommerce")

    assert isinstance(result["summary"], str)
    assert len(result["summary"]) > 0


def test_medical_fallback_requires_human_review():
    result = get_fallback_response("medical")

    assert result["human_review_required"] is True


def test_ecommerce_fallback_has_recommendation():
    result = get_fallback_response("ecommerce")

    assert isinstance(result["recommendation"], str)
    assert len(result["recommendation"]) > 0


def test_medical_fallback_has_recommendation():
    result = get_fallback_response("medical")

    assert isinstance(result["recommendation"], str)
    assert len(result["recommendation"]) > 0


def test_quantum_fallback_has_conclusion():
    result = get_quantum_fallback_response()

    assert isinstance(result["conclusion"], str)
    assert len(result["conclusion"]) > 0


def test_quantum_fallback_has_recommendation():
    result = get_quantum_fallback_response()

    assert isinstance(result["recommendation"], str)
    assert len(result["recommendation"]) > 0


def test_failure_handler_uses_fallback_source():
    result = handle_ai_failure(
        "medical",
        Exception("Service unavailable")
    )

    assert result["source"] == "fallback"
    assert result["success"] is False
