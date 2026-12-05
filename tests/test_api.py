
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


# Existing tests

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
        json={"prompt": "Analyze AI automation in online shopping"}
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
        json={"prompt": "Analyze AI automation in medical diagnosis"}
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


# Additional API tests

def test_criticality_endpoint():
    response = client.get("/api/criticality")

    assert response.status_code == 200
    assert response.json() is not None


def test_ecommerce_response_contains_risk_information():
    with patch("app.main.get_ai_response") as mock_ai:
        mock_ai.return_value = {
            "summary": "E-commerce analysis",
            "pros": ["A", "B", "C", "D", "E"],
            "cons": ["A", "B", "C", "D", "E"],
            "recommendation": "Use human oversight.",
            "human_review_required": True
        }

        response = client.post(
            "/api/analyze/ecommerce",
            json={"prompt": "Analyze e-commerce automation"}
        )

    assert response.status_code == 200
    data = response.json()
    assert "risks" in data
    assert "risk_score" in data


def test_medical_response_contains_risk_information():
    with patch("app.main.get_ai_response") as mock_ai:
        mock_ai.return_value = {
            "summary": "Medical analysis",
            "pros": ["A", "B", "C", "D", "E"],
            "cons": ["A", "B", "C", "D", "E"],
            "recommendation": "Use professional supervision.",
            "human_review_required": True
        }

        response = client.post(
            "/api/analyze/medical",
            json={"prompt": "Analyze medical AI support"}
        )

    assert response.status_code == 200
    data = response.json()
    assert "risks" in data
    assert "risk_score" in data


def test_risks_endpoint_ecommerce():
    response = client.get("/api/risks/ecommerce")

    assert response.status_code == 200
    assert len(response.json()["risks"]) > 0


def test_risks_endpoint_medical():
    response = client.get("/api/risks/medical")

    assert response.status_code == 200
    assert len(response.json()["risks"]) > 0


def test_risks_endpoint_quantum():
    response = client.get("/api/risks/quantum")

    assert response.status_code == 200
    assert len(response.json()["risks"]) > 0


def test_risks_endpoint_unknown_task():
    response = client.get("/api/risks/unknown")

    assert response.status_code == 404
