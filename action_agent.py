from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from agents import Agent


class ActionItem(BaseModel):
    action: str
    priority: str  # high, medium, low
    timeline: str  # immediate, short-term, long-term
    effort: str  # low, medium, high
    impact: str  # low, medium, high
    resources: List[str] = Field(default_factory=list)
    dependencies: List[str] = Field(default_factory=list)


class Risk(BaseModel):
    risk: str
    probability: str  # high, medium, low
    impact: str  # high, medium, low
    mitigation: str


class Opportunity(BaseModel):
    opportunity: str
    potential_value: str
    feasibility: str  # easy, moderate, hard
    next_steps: List[str] = Field(default_factory=list)


class ActionReport(BaseModel):
    executive_summary: str
    action_items: List[ActionItem] = Field(default_factory=list)
    risks: List[Risk] = Field(default_factory=list)
    opportunities: List[Opportunity] = Field(default_factory=list)
    decision_points: List[str] = Field(default_factory=list)
    success_metrics: List[str] = Field(default_factory=list)


INSTRUCTIONS = """Transform research findings into concrete actions. Extract action items with priorities and timelines, identify risks and how to mitigate them, find opportunities worth pursuing, note key decisions needed, and suggest metrics to track success. Keep it specific, time-bound, and measurable. Provide an executive summary that can be read in 30 seconds."""


action_agent = Agent(
    name="ActionAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=ActionReport,
)
