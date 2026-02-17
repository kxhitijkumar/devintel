import ollama
from app.config import LLM_MODEL

def generate_answer(query: str, context: list):
    context_block = "\n---\n".join([
        f"File: {c['file']}\nSymbol: {c['name']}\nCode:\n{c['code']}" 
        for c in context
    ])
    
    prompt = f"""You are a senior software architect analyzing a Python repository.
Given the following code components:
{context_block}

Answer the question: {query}

Provide:
1. Explanation
2. Data flow
3. Edge cases
4. Potential risks
5. Suggested improvements
"""
    
    response = ollama.generate(model=LLM_MODEL, prompt=prompt)
    return response['response']

def generate_optimization(query: str, context: list):
    """
    Specialized prompt for code refactoring and optimization.
    """
    context_block = "\n---\n".join([
        f"File: {c['file']}\nSymbol: {c['name']}\nCode:\n{c['code']}" 
        for c in context
    ])
    
    prompt = f"""You are a Senior Performance Engineer and Software Architect.
Your task is to analyze the following code snippets and suggest an OPTIMAL version.

CONTEXT FROM REPOSITORY:
{context_block}

USER REQUEST: {query}

Please provide your response in the following format:
1. ANALYSIS: Briefly identify inefficiencies (time/space complexity, readability, or bugs).
2. OPTIMIZED CODE: Provide the complete, refactored code block.
3. KEY IMPROVEMENTS: List exactly what was changed and why (e.g., "Changed list search to set for O(1) lookups").
4. TRADE-OFFS: Any potential downsides to this optimization.

Ensure the code is idiomatic, performant, and maintains the original logic.
"""
    
    response = ollama.generate(model=LLM_MODEL, prompt=prompt)
    return response['response']