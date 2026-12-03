
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_ecommerce_rejects_empty_prompt():
    response = client.post(
        "/api/analyze/ecommerce",
        json={"prompt": ""}
    )

    assert response.status_code == 422


def test_medical_rejects_short_prompt():
    response = client.post(
        "/api/analyze/medical",
        json={"prompt": "abc"}
    )

    assert response.status_code == 422


def test_ecommerce_rejects_extra_fields():
    response = client.post(
        "/api/analyze/ecommerce",
        json={
            "prompt": "Analyze e-commerce automation",
            "unexpected": "invalid field"
        }
    )

    assert response.status_code == 422


def test_quantum_rejects_invalid_criticality():
    response = client.post(
        "/api/analyze/quantum",
        json={
            "criticality": "extreme",
            "task_description": "Compare AI and quantum computing"
        }
    )

    assert response.status_code == 422


def test_unknown_endpoint():
    response = client.get("/api/unknown")

    assert response.status_code == 404
