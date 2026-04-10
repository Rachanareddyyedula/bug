from tools.log_parser import extract_errors
from tools.llm_tool import call_llm

def log_agent(logs):
    print("[Log Analyst] analyzing logs...")

    errors = extract_errors(logs)
    formatted_errors = "\n".join(errors)

    prompt = f"""
Analyze the following errors and summarize patterns, frequency, and possible causes:

Errors:
{formatted_errors}
"""
    analysis = call_llm(prompt)

    return analysis, errors