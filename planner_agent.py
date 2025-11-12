from pydantic import BaseModel
from agents import Agent

HOW_MANY_SEARCHES = 5

INSTRUCTIONS = f"Given a query, generate {HOW_MANY_SEARCHES} web search terms that would best answer it."


class WebSearchItem(BaseModel):
    reason: str
    query: str


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem]
    
planner_agent = Agent(
    name="PlannerAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=WebSearchPlan,
)