"""
Groq API client module for CoT reasoning.

This module handles the API call to Groq using a predefined CoT prompt template.
"""

import groq

# CoT Prompt Template
COT_PROMPT_TEMPLATE = """
You are a helpful math tutor. Solve the following math problem step by step using Chain-of-Thought reasoning. Show all intermediate steps clearly, and end with the final answer in the format: "Final Answer: [answer]".

Problem: {problem}

Reasoning:
"""

def call_groq_with_cot(problem: str, api_key: str) -> str:
    """
    Calls the Groq API with a CoT prompt for the given math problem.

    Args:
        problem (str): The math problem to solve.
        api_key (str): The Groq API key.

    Returns:
        str: The step-by-step solution from the model.

    Raises:
        Exception: If the API call fails or response is invalid.
    """
    client = groq.Groq(api_key=api_key)
    
    # Format the prompt
    prompt = COT_PROMPT_TEMPLATE.format(problem=problem)
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Current fast, capable model for reasoning
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000,  # Sufficient for step-by-step math
            temperature=0.1,  # Low for consistent, accurate reasoning
        )
        return response.choices[0].message.content.strip()
    except groq.APIError as e:
        raise Exception(f"Groq API error: {str(e)}")
    except Exception as e:
        raise Exception(f"Unexpected error: {str(e)}")