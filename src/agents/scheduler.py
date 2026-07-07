from crewai import Agent
from dotenv import load_dotenv
import os

load_dotenv()

def create_scheduler():
    return Agent(
        role="Project Scheduler",
        goal="Handle timelines, dependencies, and deadline tracking",
        backstory="You are a scheduling expert who ensures project timelines are realistic and dependencies are properly managed.",
        verbose=True,
        allow_delegation=False,
        llm=f"openai/{os.getenv('MODEL_NAME')}"
    )
