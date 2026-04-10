import os
from tools.code_runner import run_script

def repro_agent():
    print("[Repro Agent] generating reproduction script...")

    code = """
def process_payment(data):
    return data["amount"]

print(process_payment(None))
"""

    os.makedirs("generated", exist_ok=True)

    path = "generated/repro.py"
    with open(path, "w") as f:
        f.write(code)

    print("[Tool] Running repro script...")

    out, err = run_script(path)

    return path, out, err