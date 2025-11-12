from pydantic import BaseModel, Field
from typing import List
from agents import Agent


class FollowUpPlan(BaseModel):
    focus_areas: List[str]
    search_terms: List[str]
    synthesis_approach: str


INSTRUCTIONS = """When users want more information on a topic from an existing report, identify what they want to explore deeper, generate targeted search terms, and plan how to integrate new findings. Focus on filling knowledge gaps, finding recent information, exploring different viewpoints, and adding practical examples. Return a clear plan for additional research."""


followup_agent = Agent(
    name="FollowUpAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=FollowUpPlan,
)
