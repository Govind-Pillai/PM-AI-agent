import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from orchestrator.orchestrator import run_orchestrator
from utils.file_watcher import start_file_watcher
import threading

def main():
    watcher_thread = threading.Thread(target=start_file_watcher, daemon=True)
    watcher_thread.start()
    
    print("PM AI Agent (CrewAI + LM Studio)")
    print("Type 'exit' to quit.\n")
    while True:
        try:
            user_input = input("You: ")
        except EOFError:
            break
        if user_input.lower() == "exit":
            break
        result = run_orchestrator(user_input)
        print(f"\nAgent: {result}\n")

if __name__ == "__main__":
    main()
