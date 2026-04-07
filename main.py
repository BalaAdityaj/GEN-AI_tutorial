#!/usr/bin/env python3
"""
Minimal Chain-of-Thought Math Solver CLI Application.

This script takes a math problem as input and uses the Groq API with CoT prompting
to generate a step-by-step solution.

Usage:
    python main.py "Solve for x: 2x + 3 = 7"
    or
    python main.py  # Prompts for input interactively

Environment Variables:
    GROQ_API_KEY: Your Groq API key (required).
"""

import os
import sys
import argparse
from groq_client import call_groq_with_cot

def main():
    parser = argparse.ArgumentParser(description="Solve math problems using CoT reasoning with Groq API.")
    parser.add_argument("problem", nargs="?", help="The math problem to solve (e.g., 'Solve 2x + 3 = 7').")
    parser.add_argument("--api-key", help="Your Groq API key (or set GROQ_API_KEY env var).")
    args = parser.parse_args()

    # Get problem from argument or prompt
    if args.problem:
        problem = args.problem
    else:
        problem = input("Enter a math problem: ").strip()
        if not problem:
            print("Error: No problem provided.")
            sys.exit(1)

    # Check for API key
    api_key = args.api_key or os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY environment variable not set or --api-key not provided. Please set it with your Groq API key.")
        sys.exit(1)

    try:
        # Call the Groq client with CoT
        response = call_groq_with_cot(problem, api_key)
        print("\nStep-by-Step Solution:")
        print(response)
    except Exception as e:
        print(f"Error: Failed to process the problem. Details: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()