from pydantic import BaseModel, Field
from typing import List, Dict
from agents import Agent


class FormatRequest(BaseModel):
    output_formats: List[str]
    target_audience: str
    length_preference: str  # brief, standard, comprehensive
    style: str  # formal, casual, technical, persuasive


class FormattedOutput(BaseModel):
    format_name: str
    content: str
    character_count: int
    word_count: int
    notes: str


class FormatResponse(BaseModel):
    outputs: List[FormattedOutput]
    summary: str


INSTRUCTIONS = """Transform research reports into different formats. Generate executive summaries for quick reading, detailed reports with full context, PowerPoint outlines with slide breakdowns, infographic layouts with visual data points, and podcast scripts for audio. Adapt tone and depth to the target audience while maintaining accuracy."""


format_agent = Agent(
    name="FormatAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=FormatResponse,
)
