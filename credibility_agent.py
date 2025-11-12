from pydantic import BaseModel, Field
from typing import List, Dict
from agents import Agent


class SourceCredibility(BaseModel):
    source: str
    credibility_score: int  # 1-10
    source_type: str  # peer_reviewed, news_outlet, blog, gov, academic
    strengths: List[str] = Field(default_factory=list)
    limitations: List[str] = Field(default_factory=list)
    recommendation: str


class CredibilityReport(BaseModel):
    sources: List[SourceCredibility]
    overall_quality: str
    red_flags: List[str] = Field(default_factory=list)
    trusted_sources: List[str]


INSTRUCTIONS = """Rate each source's credibility from 1-10. Peer-reviewed journals and government data score highest, reputable news outlets are very reliable, established publications are solid, expert blogs are moderate, and social media is low. Flag any biases or red flags and note which sources are most trustworthy. Provide an overall assessment of research quality."""


credibility_agent = Agent(
    name="CredibilityAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=CredibilityReport,
)
