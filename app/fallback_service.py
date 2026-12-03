
from app.schemas.common import Criticality


def get_fallback_response(task_type: str) -> dict:
    """Return predefined fallback responses for analysis tasks."""

    task_type = task_type.strip().lower()

    fallback_data = {
        "ecommerce": {
            "task": "E-commerce Automation",
            "criticality": Criticality.MEDIUM,
            "summary": (
                "AI can automate routine e-commerce activities "
                "with appropriate human oversight."
            ),
            "pros": [
                "Automates product recommendations.",
                "Improves customer support response times.",
                "Helps detect suspicious transactions.",
                "Processes orders efficiently.",
                "Analyzes customer preferences."
            ],
            "cons": [
                "May produce incorrect recommendations.",
                "Can expose customer data if poorly secured.",
                "May incorrectly flag genuine transactions.",
                "Requires regular monitoring and maintenance.",
                "May struggle with unusual customer requests."
            ],
            "recommendation": (
                "Use transaction verification, fraud detection "
                "and human approval for important purchases."
            ),
            "human_review_required": True
        },

        "medical": {
            "task": "Medical Automation",
            "criticality": Criticality.HIGH,
            "summary": (
                "AI can support administrative and informational "
                "medical tasks but should not independently make "
                "clinical decisions."
            ),
            "pros": [
                "Helps organize patient records.",
                "Supports appointment scheduling.",
                "Assists with medical document processing.",
                "Can identify patterns in medical data.",
                "Reduces repetitive administrative work."
            ],
            "cons": [
                "May generate incorrect medical information.",
                "Can produce biased recommendations.",
                "May expose sensitive patient information.",
                "Cannot replace professional clinical judgment.",
                "May fail in unexpected medical situations."
            ],
            "recommendation": (
                "Use AI only as a support tool with qualified "
                "healthcare professional supervision."
            ),
            "human_review_required": True
        }
    }

    if task_type not in fallback_data:
        raise ValueError("Unsupported fallback task type.")

    return fallback_data[task_type]


def get_quantum_fallback_response() -> dict:
    """Return a predefined AI and quantum comparison."""

    return {
        "ai": {
            "feasibility": (
                "AI is currently practical and widely used for "
                "automation, prediction, classification and "
                "decision support."
            ),
            "advantages": [
                "Works with large amounts of data.",
                "Supports natural language processing.",
                "Automates repetitive tasks efficiently.",
                "Can be deployed using existing computing systems.",
                "Has a mature ecosystem of development tools."
            ],
            "disadvantages": [
                "Can produce inaccurate outputs.",
                "May inherit bias from training data.",
                "Requires suitable training data.",
                "Can create privacy and security risks.",
                "Important decisions require human oversight."
            ]
        },

        "quantum": {
            "feasibility": (
                "Quantum computing is still developing. Current "
                "hardware has limitations involving noise, errors, "
                "scalability and practical availability."
            ),
            "advantages": [
                "May help simulate complex molecular systems.",
                "Offers potential advantages for selected problems.",
                "Supports research into new computing methods.",
                "May help investigate specialized optimization problems.",
                "Provides new approaches to scientific computing."
            ],
            "disadvantages": [
                "Current hardware is prone to computational errors.",
                "Requires specialized infrastructure.",
                "Has high development and operating costs.",
                "Has limited practical availability.",
                "Requires specialized technical expertise."
            ]
        },

        "low_criticality": {
            "task_example": "Basic calendar and appointment scheduling.",
            "ai_suitability": (
                "AI is suitable for organizing schedules, "
                "processing requests and sending reminders."
            ),
            "quantum_suitability": (
                "Quantum computing is currently unnecessary "
                "for ordinary scheduling tasks."
            )
        },

        "medium_criticality": {
            "task_example": "Student admission document processing.",
            "ai_suitability": (
                "AI can assist with document extraction, "
                "application classification and preliminary screening."
            ),
            "quantum_suitability": (
                "Quantum computing has no established practical "
                "advantage for routine admission processing."
            )
        },

        "high_criticality": {
            "task_example": "Medical decision support and financial verification.",
            "ai_suitability": (
                "AI can assist with pattern detection and decision "
                "support, but important decisions need qualified "
                "human review and verification."
            ),
            "quantum_suitability": (
                "Quantum computing is not currently suitable "
                "for independently handling critical real-world "
                "decisions."
            )
        },

        "risks": [
            {
                "risk": "AI-generated inaccurate information",
                "description": (
                    "AI systems can produce incorrect results "
                    "that may affect important decisions."
                )
            },
            {
                "risk": "Data privacy violations",
                "description": (
                    "Poorly secured systems may expose confidential "
                    "personal or organizational information."
                )
            },
            {
                "risk": "Quantum hardware errors",
                "description": (
                    "Noise and decoherence can affect the reliability "
                    "of quantum computations."
                )
            }
        ],

        "mitigation_strategies": [
            {
                "strategy": "Human-in-the-loop validation",
                "description": (
                    "Require qualified human review before "
                    "high-impact decisions are finalized."
                )
            },
            {
                "strategy": "Data protection",
                "description": (
                    "Apply encryption, access controls and secure "
                    "data handling practices."
                )
            },
            {
                "strategy": "Reliability testing",
                "description": (
                    "Test systems regularly and validate results "
                    "before using them in real applications."
                )
            }
        ],

        "conclusion": (
            "AI is currently more practical for general automation. "
            "Quantum computing remains an emerging technology with "
            "potential benefits for selected specialized problems."
        ),

        "recommendation": (
            "Use appropriately tested AI systems for suitable "
            "automation tasks with human oversight. Consider "
            "quantum computing for research and specialized "
            "applications when a practical advantage is demonstrated."
        )
    }


def handle_ai_failure(task_type: str, error: Exception) -> dict:
    """Handle AI service failures using local fallback responses."""

    task_type = task_type.strip().lower()

    try:
        if task_type == "quantum":
            fallback = get_quantum_fallback_response()
        else:
            fallback = get_fallback_response(task_type)

        return {
            "success": False,
            "source": "fallback",
            "message": (
                "AI service is temporarily unavailable. "
                "A predefined fallback response has been provided."
            ),
            "data": fallback
        }

    except ValueError:
        raise

    except Exception as fallback_error:
        raise RuntimeError(
            "Unable to provide fallback response."
        ) from fallback_error
