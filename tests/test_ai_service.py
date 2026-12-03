
import pytest

from unittest.mock import patch

from app.ai_service import generate_structured_response
from app.schemas.common import AnalysisResult


def test_missing_api_key():
    with patch.dict("os.environ", {}, clear=True):
        with patch(
            "app.ai_service.ChatGoogleGenerativeAI"
        ) as mock_model:

            with pytest.raises(ValueError):
                generate_structured_response(
                    "Analyze e-commerce automation",
                    AnalysisResult
                )

            mock_model.assert_not_called()


def test_gemini_failure():
    with patch.dict(
        "os.environ",
        {
            "GOOGLE_API_KEY": "test-key",
            "GEMINI_MODEL": "test-model",
            "GEMINI_FALLBACK_MODEL": ""
        },
        clear=True
    ):
        with patch(
            "app.ai_service.ChatGoogleGenerativeAI",
            side_effect=Exception("Gemini unavailable")
        ):
            with pytest.raises(RuntimeError):
                generate_structured_response(
                    "Analyze e-commerce automation",
                    AnalysisResult
                )
