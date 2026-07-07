from crewai import Agent
from dotenv import load_dotenv
import os

load_dotenv()

def create_comms():
    return Agent(
        role="Communications Agent",
        goal="Draft or send notifications (email, Slack, etc.)",
        backstory="You are a communications specialist who drafts clear, professional messages for team notifications and updates.",
        verbose=True,
        allow_delegation=False,
        llm=f"openai/{os.getenv('MODEL_NAME')}"
    )
