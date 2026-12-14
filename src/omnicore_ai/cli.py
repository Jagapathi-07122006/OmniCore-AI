import argparse, json
from pathlib import Path
from .core import create_execution_plan, validate_execution_plan

def main():
    parser = argparse.ArgumentParser(description="Create and validate a structured task plan.")
    parser.add_argument("--task", required=True)
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--output")
    args = parser.parse_args()
    plan = create_execution_plan(args.task)
    plan["validation"] = validate_execution_plan(plan)
    if args.format == "markdown":
        lines = ["# OmniCore AI Execution Plan", "", f"**Task:** {plan['task']}",
                 f"**Category:** {plan['category']}", f"**Status:** {plan['execution_status']}", "", "## Steps"]
        for step in plan["steps"]:
            deps = ", ".join(step["depends_on"]) or "None"
            lines.append(f"- **{step['id']}**: {step['description']} (depends on: {deps})")
        lines += ["", "## Review notes"] + [f"- {n}" for n in plan["notes"]] + [""]
        output = "\n".join(lines)
    else:
        output = json.dumps(plan, indent=2)
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Plan written to {args.output}")
    else:
        print(output)

if __name__ == "__main__":
    main()
