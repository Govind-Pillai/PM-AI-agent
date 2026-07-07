import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from agents.planner import create_planner

print("Testing Planner creation...")
try:
    planner = create_planner()
    print("Planner created successfully!")
except Exception as e:
    print(f"Error: {e}")
