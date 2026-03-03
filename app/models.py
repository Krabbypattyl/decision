from pydantic import BaseModel
from typing import List, Optional
from pydantic import BaseModel

class DecisionRequest(BaseModel):
    goal: str
    background: str

class Option(BaseModel):
    name: str
    steps: List[str]
    expected_benefit: str
    risk_points: List[str]
    success_probability: float
    confidence_level: str
    key_assumptions: List[str]

class GeneratedResponse(BaseModel):
    options: List[Option]

class Critique(BaseModel):
    target_option: str
    issues: List[str]
    probability_adjustment: float

class EthicsReview(BaseModel):
    ethical_score: int
    risk_flags: List[str]
    long_term_risk: str
    requires_cooling_period: bool