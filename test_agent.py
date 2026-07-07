import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from orchestrator.orchestrator import run_orchestrator

print("Testing Orchestrator...")
try:
    result = run_orchestrator("Summarize the project status based on sample_prd.txt")
    print(f"\nResult: {result}")
except Exception as e:
    print(f"\nError: {e}")
