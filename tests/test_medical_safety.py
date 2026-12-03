
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


@patch("app.main.get_ai_response")
def test_medical_requires_human_review(mock_ai):
    mock_ai.return_value = {
        "summary": "AI supports medical professionals with clinical analysis.",
        "pros": [
            "Faster analysis",
            "Early detection",
            "Decision support",
            "Reduced repetitive tasks",
            "Continuous monitoring"
        ],
        "cons": [
            "Prediction errors",
            "Privacy risks",
            "Data bias",
            "Validation requirements",
            "Limited clinical judgment"
        ],
        "recommendation": "A qualified medical professional must review all important decisions.",
        "human_review_required": False
    }

    response = client.post(
        "/api/analyze/medical",
        json={
            "prompt": "Analyze AI automation in medical diagnosis"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["human_review_required"] is True
    assert data["analysis"]["human_review_required"] is True


def test_medical_request_defaults_to_high_criticality():
    from app.schemas.analysis import MedicalRequest

    request = MedicalRequest(
        prompt="Analyze AI in medical diagnosis"
    )

    assert request.criticality.value == "high"
