
from pydantic import BaseModel, Field, ConfigDict

from app.schemas.common import Criticality


class TechnologyAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid")

    feasibility: str = Field(min_length=10)

    advantages: list[str] = Field(
        min_length=5,
        max_length=5
    )

    disadvantages: list[str] = Field(
        min_length=5,
        max_length=5
    )


class CriticalityAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid")

    task_example: str
    ai_suitability: str
    quantum_suitability: str


class ComparisonRisk(BaseModel):
    risk: str
    description: str


class RiskMitigation(BaseModel):
    strategy: str
    description: str


class QuantumComparisonResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ai: TechnologyAnalysis
    quantum: TechnologyAnalysis

    low_criticality: CriticalityAnalysis
    medium_criticality: CriticalityAnalysis
    high_criticality: CriticalityAnalysis

    risks: list[ComparisonRisk] = Field(min_length=1)

    mitigation_strategies: list[RiskMitigation] = Field(
        min_length=1
    )

    conclusion: str
    recommendation: str


class ComparisonRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    criticality: Criticality

    task_description: str = Field(
        min_length=10,
        max_length=2000
    )

class QuantumAPIResponse(BaseModel):
    success: bool
    source: str
    criticality: Criticality
    comparison: QuantumComparisonResult
