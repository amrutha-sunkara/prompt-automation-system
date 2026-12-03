
from enum import Enum

from pydantic import BaseModel, Field, ConfigDict


class Criticality(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TaskRequest(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    prompt: str = Field(
        min_length=10,
        max_length=2000,
        description="Task description for AI analysis"
    )

    criticality: Criticality


class RiskItem(BaseModel):
    risk: str = Field(min_length=3)
    severity: Criticality
    mitigation: str = Field(min_length=5)


class AnalysisResponse(BaseModel):
    task: str
    criticality: Criticality

    summary: str = Field(min_length=10)

    pros: list[str] = Field(
        min_length=5,
        max_length=5
    )

    cons: list[str] = Field(
        min_length=5,
        max_length=5
    )

    risks: list[RiskItem] = Field(min_length=1)

    recommendation: str = Field(min_length=10)

    human_review_required: bool


class AnalysisResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    summary: str = Field(min_length=10)

    pros: list[str] = Field(
        min_length=5,
        max_length=5
    )

    cons: list[str] = Field(
        min_length=5,
        max_length=5
    )

    recommendation: str = Field(min_length=10)

    human_review_required: bool


class AnalysisAPIResponse(BaseModel):
    success: bool
    source: str
    task: str
    criticality: Criticality
    analysis: AnalysisResult
    risks: list[RiskItem]
    risk_score: float
    human_review_required: bool
    message: str | None = None
