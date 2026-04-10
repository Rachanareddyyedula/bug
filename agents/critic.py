from tools.llm_tool import call_llm

def critic_agent(fix):
    print("[Critic Agent] reviewing fix...")

    prompt = f"""
    Critically evaluate this fix:
    {fix}

    Identify weaknesses and edge cases.
    """

    return call_llm(prompt)