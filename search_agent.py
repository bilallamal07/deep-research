from agents import Agent, WebSearchTool, ModelSettings

INSTRUCTIONS = "Search the web and summarize results in 2-3 paragraphs (max 300 words). Focus on key points only. This feeds into a larger report so capture the essence without fluff."

search_agent = Agent(
    name="Search agent",
    instructions=INSTRUCTIONS,
    tools=[WebSearchTool(search_context_size="low")],
    model="gpt-4o-mini",
    model_settings=ModelSettings(tool_choice="required"),
)