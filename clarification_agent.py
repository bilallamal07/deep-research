from pydantic import BaseModel, Field
from typing import List, Optional
from agents import Agent


class ClarificationResponse(BaseModel):
    needs_clarification: bool
    questions: List[str] = Field(default_factory=list)
    assumptions: List[str] = Field(default_factory=list)
    search_strategy: str


INSTRUCTIONS = """Determine if a research query needs clarification before starting. Most queries are fine as-is. Only require clarification if the query is extremely vague or unclear. Single-word queries like 'marketing' or 'business' are acceptable - we can research general topics. Only block queries that are completely unintelligible or have no clear research direction."""


clarification_agent = Agent(
    name="ClarificationAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=ClarificationResponse,
)
