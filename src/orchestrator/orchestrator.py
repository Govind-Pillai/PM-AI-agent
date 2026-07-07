import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from agents.planner import create_planner
from agents.scheduler import create_scheduler
from agents.reporter import create_reporter
from agents.comms import create_comms
from rag.rag_pipeline import retrieve_context
from dotenv import load_dotenv

load_dotenv()

def classify_intent(user_input):
    user_input = user_input.lower()
    agents_needed = []
    if any(word in user_input for word in ["task", "milestone", "wbs", "create", "update task"]):
        agents_needed.append("planner")
    if any(word in user_input for word in ["timeline", "deadline", "schedule", "dependency"]):
        agents_needed.append("scheduler")
    if any(word in user_input for word in ["report", "status", "summarize", "changelog"]):
        agents_needed.append("reporter")
    if any(word in user_input for word in ["notify", "email", "slack", "message"]):
        agents_needed.append("comms")
    return list(set(agents_needed)) if agents_needed else ["reporter"]

def get_agent_instance(agent_name):
    agents = {
        "planner": create_planner,
        "scheduler": create_scheduler,
        "reporter": create_reporter,
        "comms": create_comms
    }
    return agents[agent_name]()

def run_orchestrator(user_input):
    context_docs = retrieve_context(user_input)
    context = "\n".join([doc.page_content for doc in context_docs]) if context_docs else "No relevant context found."
    
    agent_names = classify_intent(user_input)
    agents = [get_agent_instance(name) for name in agent_names]
    
    from crewai import Crew, Task
    tasks = []
    for name in agent_names:
        task = Task(
            description=f"User request: {user_input}\n\nRelevant context:\n{context}",
            agent=get_agent_instance(name),
            expected_output=f"Detailed response from {name} agent"
        )
        tasks.append(task)
    
    crew = Crew(agents=agents, tasks=tasks, verbose=True, process="sequential")
    return crew.kickoff()
