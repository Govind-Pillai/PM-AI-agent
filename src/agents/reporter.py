from crewai import Agent
from dotenv import load_dotenv
import os

load_dotenv()

def create_reporter():
    return Agent(
        role="Project Reporter",
        goal="Generate status reports, summaries, and changelogs",
        backstory="You are a reporting specialist who creates clear, concise project status updates and documentation.",
        verbose=True,
        allow_delegation=False,
        llm=f"openai/{os.getenv('MODEL_NAME')}"
    )
