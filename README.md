# Bug Reproduction Multi-Agent System

## Overview

This project implements a multi-agent system that analyzes a bug report and logs, generates a minimal reproducible script, and proposes a root-cause hypothesis with a fix plan.

The system simulates an automated debugging assistant used in engineering workflows.

---

## Setup

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_api_key_here
```

---

## Run the System

```bash
python main.py
```

---

## Agent Workflow

The system follows a structured pipeline:

Triage Agent → Log Analyst Agent → Reproduction Agent → Fix Planner Agent → Critic Agent → Orchestrator

Each agent performs a specific role:

Triage Agent: Extracts symptoms and summarizes the bug
Log Analyst Agent: Analyzes logs using tools + LLM reasoning
Reproduction Agent: Generates and runs a failing script
Fix Planner Agent: Proposes root cause and patch plan
Critic Agent: Validates and challenges the fix

---

## Input Mode

This project uses **Option B: Log + Report Only (No Repository)**.

Inputs:

data/bug_report.txt
data/logs.txt

The system generates a standalone reproduction script to simulate the failure.

---

## Reproduction

The system generates a reproducible script at:

```
generated/repro.py
```

To run manually:

```bash
python generated/repro.py
```

---

## Expected Reproduction Output

Running the repro script should produce an error:

```
TypeError: 'NoneType' object is not subscriptable
```

---

## Output

The system generates a structured JSON report:

```
output/final_report.json
```

This includes:

Bug summary
Evidence from logs
Reproduction steps
Root-cause hypothesis
Patch plan
Validation plan
Open questions

---

## Traceability

During execution, the system prints:

Agent execution steps
Tool usage (log parsing, script execution)
Reproduction output and errors

These logs help trace how the system reached its final decision.

---

## Tools Used

Log parsing tool (`log_parser.py`)
Script execution tool (`code_runner.py`)
LLM-based reasoning (`llm_tool.py`)

---

## Notes

The system does not require a full repository; it simulates failures using generated scripts.
All outputs are reproducible using the provided commands.
