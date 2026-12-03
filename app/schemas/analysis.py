
from pydantic import BaseModel, Field
from app.schemas.common import (
    TaskRequest,
    AnalysisResponse,
    Criticality
)


class EcommerceRequest(TaskRequest):
    criticality: Criticality = Criticality.MEDIUM


class MedicalRequest(TaskRequest):
    criticality: Criticality = Criticality.HIGH


class EcommerceResponse(AnalysisResponse):
    task: str = "E-commerce Automation"


class MedicalResponse(AnalysisResponse):
    task: str = "Medical Automation"
    human_review_required: bool = True


class SafetyWarning(BaseModel):
    message: str = Field(
        default="Medical information must be reviewed by a qualified healthcare professional."
    )
    human_supervision: bool = True
