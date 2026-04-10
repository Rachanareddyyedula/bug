import os
from tools.code_runner import run_script

def repro_agent():
    print("[Repro Agent] Generating reproduction script...")

    code = """
def process_payment(data):
    return data["amount"]

print(process_payment(None))
"""

    # Create folder
    os.makedirs("generated", exist_ok=True)

    # Save file
    path = "generated/repro.py"
    with open(path, "w") as f:
        f.write(code)

    print(f"[Repro Agent] Script saved at: {path}")

    # Run script
    print("[Tool] Running repro script...")

    out, err = run_script(path)

    print("\n========== REPRO OUTPUT ==========")
    print(out if out else "(no output)")

    print("\n========== REPRO ERROR ==========")
    print(err if err else "(no error)")

    print("=================================\n")

    return path, out, err