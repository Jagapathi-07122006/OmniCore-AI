"""Deterministic task classification, planning, and plan validation."""
from __future__ import annotations
import re
from typing import Any

CATEGORY_KEYWORDS = {
    "research": {"research", "analyze", "compare", "investigate", "study", "literature"},
    "development": {"build", "develop", "implement", "code", "debug", "software"},
    "documentation": {"document", "write", "report", "summarize", "draft", "explain"},
    "data": {"data", "dataset", "clean", "transform", "visualize", "metrics"},
    "planning": {"plan", "schedule", "organize", "milestone", "roadmap", "coordinate"},
}

CATEGORY_STEPS = {
    "research": ["Define the research question and scope", "Identify and review available sources", "Compare evidence and record uncertainties", "Prepare findings for human review"],
    "development": ["Clarify requirements and acceptance criteria", "Inspect the existing project and constraints", "Design a bounded implementation plan", "Implement and run relevant tests", "Review results and document limitations"],
    "documentation": ["Identify audience and purpose", "Collect the supplied facts and source material", "Draft the document structure", "Review accuracy and completeness"],
    "data": ["Identify the dataset and analysis question", "Inspect schema, quality, and missing values", "Define transformations and metrics", "Validate outputs and summarize findings"],
    "planning": ["Define the goal and desired outcome", "List constraints, resources, and dependencies", "Order milestones and assign owners", "Add checkpoints and review risks"],
    "general": ["Clarify the requested outcome", "Identify constraints and required inputs", "Break the task into reviewable steps", "Confirm the plan with the user"],
}

def classify_task(task: str, keyword_groups: dict[str, set[str]] | None = None) -> dict[str, Any]:
    if not isinstance(task, str) or not task.strip():
        raise ValueError("Task description must not be empty")
    groups = keyword_groups or CATEGORY_KEYWORDS
    words = set(re.findall(r"[a-z0-9]+", task.lower()))
    scores = {category: sorted(words & set(keywords)) for category, keywords in groups.items()}
    best = max(scores, key=lambda category: (len(scores[category]), category)) if scores else "general"
    matches = scores.get(best, [])
    if not matches:
        best = "general"
    total = max(1, len(words))
    return {
        "category": best,
        "matched_terms": matches,
        "match_ratio": round(len(matches) / total, 3),
        "needs_clarification": best == "general" or len(matches) == 1,
    }

def create_execution_plan(task: str, category: str | None = None) -> dict[str, Any]:
    classification = classify_task(task)
    selected = category or classification["category"]
    if selected not in CATEGORY_STEPS:
        raise ValueError(f"Unsupported category: {selected}")
    descriptions = CATEGORY_STEPS[selected]
    steps = []
    for index, description in enumerate(descriptions, start=1):
        steps.append({
            "id": f"step-{index}",
            "description": description,
            "depends_on": [f"step-{index-1}"] if index > 1 else [],
            "requires_human_review": index == len(descriptions),
        })
    return {
        "task": task.strip(),
        "category": selected,
        "classification": classification,
        "steps": steps,
        "execution_status": "planned_not_executed",
        "notes": ["This output is a proposed plan; no actions have been executed."],
    }

def validate_execution_plan(plan: dict[str, Any]) -> dict[str, Any]:
    errors = []
    if not isinstance(plan, dict):
        return {"valid": False, "errors": ["Plan must be an object"]}
    if not isinstance(plan.get("task"), str) or not plan["task"].strip():
        errors.append("Missing task description")
    steps = plan.get("steps")
    if not isinstance(steps, list) or not steps:
        errors.append("Plan must contain a non-empty steps list")
        return {"valid": False, "errors": errors}
    ids = []
    for i, step in enumerate(steps):
        if not isinstance(step, dict):
            errors.append(f"Step at index {i} must be an object")
            continue
        if not isinstance(step.get("id"), str) or not step["id"]:
            errors.append(f"Step at index {i} has no valid id")
        else:
            ids.append(step["id"])
        if not isinstance(step.get("description"), str) or not step["description"].strip():
            errors.append(f"Step at index {i} has no description")
        if not isinstance(step.get("depends_on", []), list):
            errors.append(f"Step at index {i} has invalid depends_on")
    if len(ids) != len(set(ids)):
        errors.append("Duplicate step IDs")
    known = set(ids)
    graph = {}
    for step in steps:
        if not isinstance(step, dict) or not isinstance(step.get("id"), str):
            continue
        deps = step.get("depends_on", [])
        for dep in deps if isinstance(deps, list) else []:
            if dep not in known:
                errors.append(f"Unknown dependency '{dep}' in step '{step['id']}'")
        graph[step["id"]] = deps if isinstance(deps, list) else []
    visiting, visited = set(), set()
    def visit(node: str) -> bool:
        if node in visiting:
            return True
        if node in visited:
            return False
        visiting.add(node)
        for dep in graph.get(node, []):
            if dep in graph and visit(dep):
                return True
        visiting.remove(node)
        visited.add(node)
        return False
    if any(visit(node) for node in graph if node not in visited):
        errors.append("Dependency cycle detected")
    return {"valid": not errors, "errors": errors, "step_count": len(steps)}
