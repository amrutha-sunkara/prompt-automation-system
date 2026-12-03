
import pytest
from pydantic import ValidationError

from app.schemas.comparison import (
    ComparisonRequest,
    QuantumComparisonResult
)


def test_valid_comparison_request():
    request = ComparisonRequest(
        criticality="high",
        task_description="Compare AI and quantum computing for medical diagnosis"
    )

    assert request.criticality.value == "high"


def test_invalid_criticality():
    with pytest.raises(ValidationError):
        ComparisonRequest(
            criticality="invalid",
            task_description="Compare AI and quantum computing"
        )


def test_missing_task_description():
    with pytest.raises(ValidationError):
        ComparisonRequest(
            criticality="high"
        )


def test_empty_task_description():
    with pytest.raises(ValidationError):
        ComparisonRequest(
            criticality="high",
            task_description=""
        )
