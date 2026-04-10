from tools.llm_tool import call_llm

def triage_agent(report):
    print("[Triage Agent] analyzing bug report...")

    prompt = f"""
    Extract:
    - issue
    - expected vs actual
    - environment

    Bug Report:
    {report}
    """

    return call_llm(prompt)