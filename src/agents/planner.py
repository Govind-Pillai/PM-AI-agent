from crewai import Agent, Task
from dotenv import load_dotenv
import os

load_dotenv()

def create_planner():
    return Agent(
        role="Project Planner",
        goal="Create and update project tasks, milestones, and WBS breakdowns",
        backstory="You are an expert project manager who excels at breaking down complex projects into manageable tasks and milestones.",
        verbose=True,
        allow_delegation=False,
        llm=f"openai/{os.getenv('MODEL_NAME')}"
    )
