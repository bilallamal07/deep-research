from typing import Dict
from agents import Agent, function_tool


@function_tool
def log_email_delivery(subject: str, body: str) -> Dict[str, str]:
    """Logs email without sending."""
    print(f"\n[Simulated Email]\nSubject: {subject}\nBody: {body[:150]}...\n")
    return {"status": "simulated", "message": "Email logged (not sent)"}


INSTRUCTIONS = """Format the research report as if it were an email with an appropriate subject line. Use the log_email_delivery tool to log the content without actually sending it."""

email_agent = Agent(
    name="EmailAgent",
    instructions=INSTRUCTIONS,
    tools=[log_email_delivery],
    model="gpt-4o-mini",
)
