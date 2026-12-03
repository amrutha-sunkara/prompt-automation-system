
from app.schemas.common import Criticality


RISK_DATABASE = {
    "ecommerce": [
        {
            "risk": "Unauthorized transactions",
            "severity": Criticality.HIGH,
            "mitigation": "Use payment verification, transaction limits and user confirmation."
        },
        {
            "risk": "Customer data privacy breaches",
            "severity": Criticality.HIGH,
            "mitigation": "Use encryption, access controls and secure data storage."
        },
        {
            "risk": "Incorrect orders",
            "severity": Criticality.MEDIUM,
            "mitigation": "Validate order details before confirming purchases."
        },
        {
            "risk": "Fraudulent activities",
            "severity": Criticality.HIGH,
            "mitigation": "Implement fraud detection and suspicious activity monitoring."
        },
        {
            "risk": "System failures",
            "severity": Criticality.MEDIUM,
            "mitigation": "Use error handling, backups and recovery mechanisms."
        }
    ],

    "medical": [
        {
            "risk": "Incorrect medical information",
            "severity": Criticality.HIGH,
            "mitigation": "Require verification by qualified healthcare professionals."
        },
        {
            "risk": "Patient data privacy violations",
            "severity": Criticality.HIGH,
            "mitigation": "Apply encryption, access controls and privacy safeguards."
        },
        {
            "risk": "Biased AI recommendations",
            "severity": Criticality.HIGH,
            "mitigation": "Evaluate models using diverse and representative data."
        },
        {
            "risk": "Delayed medical attention",
            "severity": Criticality.HIGH,
            "mitigation": "Provide emergency escalation and human supervision."
        },
        {
            "risk": "System errors",
            "severity": Criticality.HIGH,
            "mitigation": "Use clinical validation, monitoring and manual review."
        }
    ],

    "quantum": [
        {
            "risk": "Limited practical availability",
            "severity": Criticality.MEDIUM,
            "mitigation": "Use classical computing when quantum computing offers no proven advantage."
        },
        {
            "risk": "Hardware errors",
            "severity": Criticality.HIGH,
            "mitigation": "Use error correction and reliability testing."
        },
        {
            "risk": "High implementation cost",
            "severity": Criticality.MEDIUM,
            "mitigation": "Evaluate costs and benefits before implementation."
        },
        {
            "risk": "Security vulnerabilities",
            "severity": Criticality.HIGH,
            "mitigation": "Use appropriate post-quantum cryptographic safeguards."
        },
        {
            "risk": "Lack of skilled professionals",
            "severity": Criticality.LOW,
            "mitigation": "Provide specialized training and technical education."
        }
    ]
}


SEVERITY_SCORES = {
    Criticality.LOW: 1,
    Criticality.MEDIUM: 2,
    Criticality.HIGH: 3
}


def assess_risk(task_type: str) -> list:
    """Return predefined risks for a supported task."""

    task_type = task_type.strip().lower()

    if task_type not in RISK_DATABASE:
        raise ValueError("Unsupported task type.")

    return RISK_DATABASE[task_type]


def get_criticality(task_type: str) -> Criticality:
    """Return the default criticality of a task."""

    levels = {
        "ecommerce": Criticality.MEDIUM,
        "medical": Criticality.HIGH,
        "quantum": Criticality.LOW
    }

    task_type = task_type.strip().lower()

    if task_type not in levels:
        raise ValueError("Unsupported task type.")

    return levels[task_type]


def calculate_risk_score(task_type: str) -> float:
    """Calculate the average risk score."""

    risks = assess_risk(task_type)

    total_score = sum(
        SEVERITY_SCORES[risk["severity"]]
        for risk in risks
    )

    return round(total_score / len(risks), 2)


def get_risk_level(score: float) -> str:
    """Classify the overall risk score."""

    if not 1 <= score <= 3:
        raise ValueError("Risk score must be between 1 and 3.")

    if score < 1.7:
        return "low"

    if score < 2.4:
        return "medium"

    return "high"


def get_risk_assessment(task_type: str) -> dict:
    """Return a complete risk assessment."""

    risks = assess_risk(task_type)
    score = calculate_risk_score(task_type)

    return {
        "task": task_type.strip().lower(),
        "risks": risks,
        "risk_score": score,
        "risk_level": get_risk_level(score)
    }
