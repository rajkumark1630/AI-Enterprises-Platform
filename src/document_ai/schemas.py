from pydantic import BaseModel, Field
from typing import List




class CandidateAnalysis(BaseModel):


    candidate_name: str


    skills: List[str]


    education: List[str]


    experience_years: float = Field(ge=0)


    job_suitability_score: int = Field(
        ge=0,
        le=100
    )


    strengths: List[str]


    skill_gaps: List[str]


    reasoning: str


    recommendation: str