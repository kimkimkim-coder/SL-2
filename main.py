import os
import sys
from dotenv import load_dotenv

# Load environment variables (like GEMINI_API_KEY)
load_dotenv()

from core.loop import start_loop

if __name__ == "__main__":
    print("Welcome to DR.S2 (SL-2 Project)")
    print("-------------------------------")
    if not os.getenv("GEMINI_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print("WARNING: No API key found. Please set GEMINI_API_KEY or OPENAI_API_KEY in a .env file or environment.")
        # Proceed anyway, litellm might fail or have a local model set
    
    initial_objective = "Explore your environment and print out a summary of the files you find."
    if len(sys.argv) > 1:
        initial_objective = " ".join(sys.argv[1:])
        
    start_loop(initial_objective)
