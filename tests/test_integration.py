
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
        json={
            "prompt": "Analyze AI automation in online shopping"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["source"] == "fallback"
    assert "analysis" in data
