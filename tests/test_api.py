
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200


@patch("app.main.get_ai_response")
def test_ecommerce_endpoint(mock_ai):
    mock_ai.return_value = {
        "summary": "AI can automate routine e-commerce operations.",
        "pros": [
            "Faster processing",
            "Improved recommendations",
            "Reduced manual work",
            "Continuous availability",
            "Better data analysis"
        ],
        "cons": [
            "Initial setup cost",
            "Privacy concerns",
            "Possible errors",
            "Maintenance needs",
            "Limited human judgment"
        ],
        "recommendation": "Use AI with human oversight for sensitive transactions.",
        "human_review_required": True
    }

    response = client.post(
        "/api/analyze/ecommerce",
        json={
            "prompt": "Analyze AI automation in online shopping"
        }
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert len(response.json()["analysis"]["pros"]) == 5


@patch("app.main.get_ai_response")
def test_medical_endpoint(mock_ai):
    mock_ai.return_value = {
        "summary": "AI can support medical professionals in clinical workflows.",
        "pros": [
            "Faster data analysis",
            "Decision support",
            "Early pattern detection",
            "Reduced repetitive work",
            "Improved monitoring"
        ],
        "cons": [
            "Incorrect predictions",
            "Patient privacy risks",
            "Bias in training data",
            "High validation costs",
            "Dependence on data quality"
        ],
        "recommendation": "AI should support, not replace, qualified healthcare professionals.",
        "human_review_required": True
    }

    response = client.post(
        "/api/analyze/medical",
        json={
            "prompt": "Analyze AI automation in medical diagnosis"
        }
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["human_review_required"] is True
    assert response.json()["analysis"]["human_review_required"] is True


@patch("app.main.get_quantum_response")
def test_quantum_endpoint(mock_quantum):
    mock_quantum.return_value = {
        "ai": {
            "feasibility": "Highly feasible",
            "advantages": ["A", "B", "C", "D", "E"],
            "disadvantages": ["A", "B", "C", "D", "E"]
        },
        "quantum": {
            "feasibility": "Currently experimental",
            "advantages": ["A", "B", "C", "D", "E"],
            "disadvantages": ["A", "B", "C", "D", "E"]
        },
        "low_criticality": {
            "task_example": "Basic scheduling",
            "ai_suitability": "Suitable",
            "quantum_suitability": "Limited"
        },
        "medium_criticality": {
            "task_example": "Fraud detection",
            "ai_suitability": "Suitable with oversight",
            "quantum_suitability": "Experimental"
        },
        "high_criticality": {
            "task_example": "Medical diagnosis",
            "ai_suitability": "Decision support only",
            "quantum_suitability": "Not currently suitable"
        },
        "risks": [
            {
                "risk": "Data errors",
                "description": "Incorrect input can affect results."
            }
        ],
        "mitigation_strategies": [
            {
                "strategy": "Human oversight",
                "description": "Review important decisions."
            }
        ],
        "conclusion": "AI is more practical for current automation tasks.",
        "recommendation": "Use AI with suitable safeguards and human supervision."
    }

    response = client.post(
        "/api/analyze/quantum",
        json={
            "criticality": "medium",
            "task_description": "Compare AI and quantum computing"
        }
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert len(response.json()["comparison"]["ai"]["advantages"]) == 5
