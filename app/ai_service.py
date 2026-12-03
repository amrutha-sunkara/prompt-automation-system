
import os
import logging

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.schemas.common import AnalysisResult
from app.schemas.comparison import QuantumComparisonResult


load_dotenv()

logger = logging.getLogger(__name__)


def generate_structured_response(prompt: str, schema):
    """Generate a structured and validated response using Gemini."""

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    primary_model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    fallback_model = os.getenv("GEMINI_FALLBACK_MODEL")

    models = [primary_model]

    if fallback_model and fallback_model != primary_model:
        models.append(fallback_model)

    accuracy_instruction = """
    Important accuracy requirements:
    - Provide realistic and technically accurate information.
    - Do not invent facts, statistics or performance claims.
    - Clearly distinguish current capabilities from future possibilities.
    - Do not claim quantum computing provides universal speedups.
    - Explain quantum computing limitations honestly.
    - Do not present AI or quantum systems as completely error-free.
    - Follow all requested list lengths and output fields exactly.
    """

    complete_prompt = accuracy_instruction + "\n" + prompt

    last_error = None

    for model_name in models:
        try:
            logger.info("Trying Gemini model: %s", model_name)

            model = ChatGoogleGenerativeAI(
                model=model_name,
                google_api_key=api_key,
                max_retries=2,
                timeout=30
            )

            structured_model = model.with_structured_output(schema)

            response = structured_model.invoke(complete_prompt)

            validated_response = schema.model_validate(response)

            logger.info(
                "Successfully generated response using %s",
                model_name
            )

            return validated_response.model_dump()

        except Exception as error:
            last_error = error

            logger.exception(
                "Gemini model %s failed",
                model_name
            )

    raise RuntimeError(
        "All configured Gemini models are temporarily unavailable."
    ) from last_error


def get_ai_response(prompt: str) -> dict:
    """Generate e-commerce or medical automation analysis."""

    return generate_structured_response(
        prompt,
        AnalysisResult
    )


def get_quantum_response(prompt: str) -> dict:
    """Generate an AI and quantum computing comparison."""

    return generate_structured_response(
        prompt,
        QuantumComparisonResult
    )
