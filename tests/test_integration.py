
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


@patch(
    "app.main.get_quantum_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_quantum_fallback_integration(mock_ai):
    response = client.post(
        "/api/analyze/quantum",
        json={
            "criticality": "medium",
            "task_description": "Compare AI and quantum computing"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is False
    assert data["source"] == "fallback"
    assert "comparison" in data


@patch(
    "app.main.get_ai_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_ecommerce_fallback_integration(mock_ai):
    response = client.post(
        "/api/analyze/ecommerce",
        json={"prompt": "Analyze AI automation in online shopping"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["source"] == "fallback"
    assert "analysis" in data


# Additional integration tests

@patch(
    "app.main.get_ai_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_medical_fallback_integration(mock_ai):
    response = client.post(
        "/api/analyze/medical",
        json={"prompt": "Analyze AI support in medical diagnosis"}
    )

    assert response.status_code == 200
    assert response.json()["source"] == "fallback"


@patch(
    "app.main.get_ai_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_medical_fallback_requires_human_review(mock_ai):
    response = client.post(
        "/api/analyze/medical",
        json={"prompt": "Analyze AI support in medical diagnosis"}
    )

    assert response.json()["human_review_required"] is True
    assert response.json()["analysis"]["human_review_required"] is True


@patch(
    "app.main.get_ai_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_ecommerce_fallback_requires_human_review(mock_ai):
    response = client.post(
        "/api/analyze/ecommerce",
        json={"prompt": "Analyze AI automation in online shopping"}
    )

    assert response.json()["human_review_required"] is True


@patch("app.main.get_ai_response")
def test_ecommerce_gemini_success_integration(mock_ai):
    mock_ai.return_value = {
        "summary": "E-commerce automation analysis",
        "pros": ["A", "B", "C", "D", "E"],
        "cons": ["A", "B", "C", "D", "E"],
        "recommendation": "Use human oversight.",
        "human_review_required": False
    }

    response = client.post(
        "/api/analyze/ecommerce",
        json={"prompt": "Analyze e-commerce automation"}
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["source"] == "gemini"


@patch("app.main.get_ai_response")
def test_medical_gemini_success_integration(mock_ai):
    mock_ai.return_value = {
        "summary": "Medical AI support analysis",
        "pros": ["A", "B", "C", "D", "E"],
        "cons": ["A", "B", "C", "D", "E"],
        "recommendation": "Use professional supervision.",
        "human_review_required": False
    }

    response = client.post(
        "/api/analyze/medical",
        json={"prompt": "Analyze medical AI support"}
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["human_review_required"] is True


@patch(
    "app.main.get_quantum_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_quantum_fallback_response_contains_comparison(mock_ai):
    response = client.post(
        "/api/analyze/quantum",
        json={
            "criticality": "high",
            "task_description": "Compare AI and quantum computing"
        }
    )

    assert response.status_code == 200
    comparison = response.json()["comparison"]
    assert "ai" in comparison
    assert "quantum" in comparison


@patch(
    "app.main.handle_ai_failure",
    side_effect=RuntimeError("Fallback unavailable")
)
@patch(
    "app.main.get_ai_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_ecommerce_returns_503_when_fallback_fails(mock_ai, mock_fallback):
    response = client.post(
        "/api/analyze/ecommerce",
        json={"prompt": "Analyze e-commerce automation"}
    )

    assert response.status_code == 503


@patch(
    "app.main.handle_ai_failure",
    side_effect=RuntimeError("Fallback unavailable")
)
@patch(
    "app.main.get_ai_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_medical_returns_503_when_fallback_fails(mock_ai, mock_fallback):
    response = client.post(
        "/api/analyze/medical",
        json={"prompt": "Analyze medical AI support"}
    )

    assert response.status_code == 503


@patch(
    "app.main.handle_ai_failure",
    side_effect=RuntimeError("Fallback unavailable")
)
@patch(
    "app.main.get_quantum_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_quantum_returns_503_when_fallback_fails(mock_ai, mock_fallback):
    response = client.post(
        "/api/analyze/quantum",
        json={
            "criticality": "medium",
            "task_description": "Compare AI and quantum computing"
        }
    )

    assert response.status_code == 503


@patch(
    "app.main.get_ai_response",
    side_effect=RuntimeError("Gemini unavailable")
)
def test_medical_fallback_contains_risk_information(mock_ai):
    response = client.post(
        "/api/analyze/medical",
        json={"prompt": "Analyze medical AI support"}
    )

    assert response.status_code == 200
    assert len(response.json()["risks"]) > 0
    assert response.json()["risk_score"] == 3.0
