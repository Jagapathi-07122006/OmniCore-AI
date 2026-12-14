# OmniCore AI

OmniCore AI is a deterministic task-orchestration prototype. It classifies a task description, creates an ordered execution plan, and validates dependencies.

## Features
- Rule-based task classification.
- Ordered plan generation with step IDs.
- Explicit dependencies and review checkpoints.
- Plan validation for missing fields, duplicate IDs, missing dependencies, and cycles.
- JSON and Markdown output.

## Limits
This version plans and validates workflows; it does not execute them, call external agents, browse the web, or connect to external services. Classification is keyword-based, not LLM-powered.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
PYTHONPATH=src python -m omnicore_ai.cli --task "Research renewable energy storage options" --format markdown --output plan.md
```

## Test and validate
```bash
PYTHONPATH=src pytest -q
python verification/readiness_audit.py
python verification/security_audit.py
opengap validate -d .
```
