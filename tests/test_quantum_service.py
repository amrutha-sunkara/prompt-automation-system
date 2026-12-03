
from unittest.mock import patch

from app.ai_service import get_quantum_response
from app.schemas.comparison import QuantumComparisonResult


@patch("app.ai_service.generate_structured_response")
def test_quantum_service_uses_correct_schema(mock_generate):
    mock_generate.return_value = {
        "conclusion": "AI is more practical for current automation.",
        "recommendation": "Use AI with appropriate human oversight."
    }

    get_quantum_response("Compare AI and quantum computing")

    mock_generate.assert_called_once_with(
        "Compare AI and quantum computing",
        QuantumComparisonResult
    )
