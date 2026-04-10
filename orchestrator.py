import json
import os
from agents.triage import triage_agent
from agents.log_analyst import log_agent
from agents.repro import repro_agent
from agents.fix_planner import fix_agent
from agents.critic import critic_agent


def load_data():
    with open("data/bug_report.txt") as f:
        report = f.read()

    with open("data/logs.txt") as f:
        logs = f.read()

    return report, logs


# Parse LLM output into structured sections
def parse_fix_sections(fix_text):
    sections = {
        "root_cause": "",
        "patch_plan": "",
        "validation_plan": ""
    }

    current = None
    lines = fix_text.split("\n")

    for line in lines:
        line = line.strip()

        if line.startswith("ROOT_CAUSE"):
            current = "root_cause"
            continue
        elif line.startswith("PATCH_PLAN"):
            current = "patch_plan"
            continue
        elif line.startswith("VALIDATION_PLAN"):
            current = "validation_plan"
            continue

        if current:
            sections[current] += line + "\n"

    for key in sections:
        sections[key] = sections[key].strip()

    return sections


def run_bug_system():
    print("\n🚀 BUG SYSTEM STARTED\n")

    report, logs = load_data()

    print("\n📄 BUG REPORT:\n", report)
    print("\n📜 LOGS:\n", logs)

    # ✅ Handoff prints added
    print("\n[Orchestrator] → Triage Agent")
    triage = triage_agent(report)

    print("\n[Orchestrator] → Log Analyst Agent")
    log_analysis, errors = log_agent(logs)

    print("\n[Orchestrator] → Reproduction Agent")
    repro_path, out, err = repro_agent()

    print("\n[Orchestrator] → Fix Planner Agent")
    fix = fix_agent(triage, errors, err)

    print("\n[Orchestrator] → Critic Agent")
    critique = critic_agent(fix)

    repro_relative = os.path.relpath(repro_path)

    # Clean absolute path from error
    clean_error = err.replace(os.getcwd(), "").strip()

    parsed_sections = parse_fix_sections(fix)

    root_cause = parsed_sections["root_cause"]
    patch_plan = parsed_sections["patch_plan"]
    validation_plan = parsed_sections["validation_plan"]

    open_questions = [
        "What upstream service is passing None as input?",
        "Is there input validation at API layer?",
        "Are there missing null checks in other modules?",
        "How frequently is this error occurring in production?",
        "Are similar crashes happening in other workflows?"
    ]

    confidence_score = round(min(1.0, 0.5 + 0.1 * len(errors)), 2)

    final_output = {
        "bug_summary": {
            "description": triage,
            "severity": "High",
            "impact": "User-facing payment failure causing crashes",
            "severity_reason": "Crash occurs during critical payment flow affecting transactions"
        },
        "evidence": {
            "log_errors": errors,
            "frequency": f"Detected {len(errors)} error occurrences in logs"
        },
        "reproduction": {
            "steps": [
                "Navigate to project root directory",
                "Run: python generated/repro.py",
                "Observe TypeError when None is passed to process_payment"
            ],
            "script_path": repro_relative,
            "observed_error": clean_error
        },
        "root_cause": {
            "hypothesis": root_cause,
            "confidence": confidence_score
        },
        "patch_plan": {
            "approach": f"{patch_plan}\nAdd input validation to ensure data is not None before accessing dictionary keys.",
            "files_to_modify": ["payment_module.py"],
            "risks": [
                "May affect existing payment flows",
                "Edge cases with null handling"
            ]
        },
        "validation_plan": {
            "tests": validation_plan,
            "checks": [
                "Ensure no crash on None input",
                "Verify successful payment flow",
                "Run regression tests"
            ]
        },
        "critic_review": critique,
        "open_questions": open_questions
    }

    os.makedirs("output", exist_ok=True)

    with open("output/final_report.json", "w") as f:
        json.dump(final_output, f, indent=4)

    print("\n[Orchestrator] Final report saved at output/final_report.json")

    print("\nFINAL OUTPUT:\n")
    print(json.dumps(final_output, indent=4))

    return final_output