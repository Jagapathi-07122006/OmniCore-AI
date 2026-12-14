import pytest
from omnicore_ai.core import classify_task, create_execution_plan, validate_execution_plan

def test_classifies_development_task():
    result = classify_task("Build and implement a software tool")
    assert result["category"] == "development"

def test_creates_ordered_plan():
    plan = create_execution_plan("Research and compare energy storage")
    assert plan["category"] == "research"
    assert plan["steps"][1]["depends_on"] == ["step-1"]
    assert plan["execution_status"] == "planned_not_executed"

def test_validates_generated_plan():
    assert validate_execution_plan(create_execution_plan("Write a report"))["valid"]

def test_detects_unknown_dependency():
    plan = {"task": "x", "steps": [{"id": "a", "description": "A", "depends_on": ["missing"]}]}
    result = validate_execution_plan(plan)
    assert not result["valid"]
    assert any("Unknown dependency" in e for e in result["errors"])

def test_rejects_empty_task():
    with pytest.raises(ValueError):
        create_execution_plan("  ")

def test_detects_cycle():
    plan = {"task": "x", "steps": [
        {"id": "a", "description": "A", "depends_on": ["b"]},
        {"id": "b", "description": "B", "depends_on": ["a"]},
    ]}
    assert any("cycle" in e.lower() for e in validate_execution_plan(plan)["errors"])
