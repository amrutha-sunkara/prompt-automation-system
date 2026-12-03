
import logging

from fastapi import FastAPI, HTTPException

from app.ai_service import get_ai_response, get_quantum_response
from app.risk_engine import assess_risk, calculate_risk_score
from app.fallback_service import handle_ai_failure
from app.schemas.common import (
    Criticality,
    AnalysisAPIResponse,
    AnalysisResult
)
from app.schemas.analysis import EcommerceRequest, MedicalRequest
from app.schemas.comparison import ComparisonRequest, QuantumAPIResponse


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="Prompt Automation System",
    description="AI-powered criticality and automation risk assessment using Gemini.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Prompt Automation API is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


def run_analysis(
    task_type: str,
    prompt: str,
    criticality: Criticality
):
    """Run structured AI analysis with risk assessment and fallback."""

    human_review = task_type in ("ecommerce", "medical")

    ai_prompt = f"""
    You are an expert AI automation and risk assessment analyst.

    Analyze this automation task:

    Task category: {task_type}
    Criticality: {criticality.value}
    User prompt: {prompt}

    Provide:
    - A clear summary.
    - Exactly five advantages.
    - Exactly five disadvantages.
    - A practical recommendation.
    - Whether human review is required.

    For e-commerce, include payment verification, fraud prevention,
    privacy and human approval for important transactions.

    For medical tasks, never recommend independent diagnosis
    or treatment decisions. Qualified healthcare professional
    supervision is mandatory.

    Return accurate and realistic information.
    """

    try:
        ai_result = get_ai_response(ai_prompt)

        # Enforce the application's human-review policy.
        # Medical analysis must always require human review.
        analysis = AnalysisResult(
            summary=ai_result["summary"],
            pros=ai_result["pros"],
            cons=ai_result["cons"],
            recommendation=ai_result["recommendation"],
            human_review_required=human_review
        )

        return AnalysisAPIResponse(
            success=True,
            source="gemini",
            task=task_type,
            criticality=criticality,
            analysis=analysis,
            risks=assess_risk(task_type),
            risk_score=calculate_risk_score(task_type),
            human_review_required=analysis.human_review_required
        )

    except Exception as error:
        logger.exception("AI analysis failed for %s", task_type)

        try:
            fallback = handle_ai_failure(task_type, error)

            fallback_data = fallback["data"]

            analysis = AnalysisResult(
                summary=fallback_data["summary"],
                pros=fallback_data["pros"],
                cons=fallback_data["cons"],
                recommendation=fallback_data["recommendation"],
                human_review_required=human_review
            )

            return AnalysisAPIResponse(
                success=False,
                source="fallback",
                task=task_type,
                criticality=criticality,
                analysis=analysis,
                risks=assess_risk(task_type),
                risk_score=calculate_risk_score(task_type),
                human_review_required=analysis.human_review_required,
                message=fallback["message"]
            )

        except Exception as fallback_error:
            logger.exception("Fallback service failed")

            raise HTTPException(
                status_code=503,
                detail="AI and fallback services are temporarily unavailable."
            ) from fallback_error


@app.post(
    "/api/analyze/ecommerce",
    response_model=AnalysisAPIResponse
)
def analyze_ecommerce(request: EcommerceRequest):
    return run_analysis(
        "ecommerce",
        request.prompt,
        request.criticality
    )


@app.post(
    "/api/analyze/medical",
    response_model=AnalysisAPIResponse
)
def analyze_medical(request: MedicalRequest):
    return run_analysis(
        "medical",
        request.prompt,
        request.criticality
    )


@app.post(
    "/api/analyze/quantum",
    response_model=QuantumAPIResponse
)
def analyze_quantum(request: ComparisonRequest):
    """Compare AI and quantum computing with fallback support."""

    prompt = f"""
    You are an expert in artificial intelligence,
    quantum computing and automation risk assessment.

    Compare AI and quantum computing for this task:

    {request.task_description}

    Criticality level: {request.criticality.value}

    Provide:

    1. AI feasibility.
    2. Exactly five AI advantages.
    3. Exactly five AI disadvantages.
    4. Quantum computing feasibility.
    5. Exactly five quantum computing advantages.
    6. Exactly five quantum computing disadvantages.

    Analyze all three criticality levels:

    - Low criticality
    - Medium criticality
    - High criticality

    For each level, provide an example task and explain
    the suitability of AI and quantum computing.

    Include practical risks and mitigation strategies.

    Explain current quantum computing hardware,
    reliability and scalability limitations.

    Do not claim quantum computing provides universal
    speedups or replaces classical computing.

    Give a clear conclusion and final recommendation.
    """

    try:
        result = get_quantum_response(prompt)

        return {
            "success": True,
            "source": "gemini",
            "criticality": request.criticality.value,
            "comparison": result
        }

    except Exception as error:
        logger.exception("Quantum comparison failed")

        try:
            fallback = handle_ai_failure("quantum", error)

            return {
                "success": False,
                "source": "fallback",
                "criticality": request.criticality.value,
                "comparison": fallback["data"]
            }

        except Exception as fallback_error:
            logger.exception("Quantum fallback failed")

            raise HTTPException(
                status_code=503,
                detail="AI and quantum fallback services are unavailable."
            ) from fallback_error


@app.get("/api/risks/{task_type}")
def get_risks(task_type: str):
    try:
        return {
            "task": task_type,
            "risks": assess_risk(task_type),
            "risk_score": calculate_risk_score(task_type)
        }

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        ) from error


@app.get("/api/criticality")
def get_criticality_levels():
    return {
        "levels": [
            "low",
            "medium",
            "high"
        ],
        "description": {
            "low": "Tasks with minimal impact if errors occur.",
            "medium": "Tasks involving financial or operational consequences.",
            "high": "Tasks involving health, safety or significant consequences."
        }
    }
