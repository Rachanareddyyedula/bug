from tools.llm_tool import call_llm

def fix_agent(triage, logs, repro_error):
    print("[Fix Planner] generating fix...")

    prompt = f"""
    Based on:
    Triage: {triage}
    Logs: {logs}
    Repro Error: {repro_error}

    Return STRICTLY in this format:

    ROOT_CAUSE:
    <explanation>

    PATCH_PLAN:
    <fix steps>

    VALIDATION_PLAN:
    <testing steps>
    """

    return call_llm(prompt)