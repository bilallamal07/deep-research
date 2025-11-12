from pydantic import BaseModel, Field
from agents import Agent

INSTRUCTIONS = "Create a detailed report from research summaries. Start with an outline, then write a comprehensive markdown report. Aim for 5-10 pages, at least 1000 words."


class ReportData(BaseModel):
    short_summary: str
    markdown_report: str
    follow_up_questions: list[str]


writer_agent = Agent(
    name="WriterAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=ReportData,
)