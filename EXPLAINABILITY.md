# OmniCore AI — Implementation Explainability

## Decision and Reasoning
The implementation in `src/omnicore_ai/core.py` normalizes the task text and compares its words with explicit keyword groups in `CATEGORY_KEYWORDS`. The category with the highest number of matching terms is selected. If no category reaches the configured minimum, the task is marked `general` and a clarification note is added. The planner then creates a deterministic sequence of steps based on the category. This is rule-based classification and planning, not LLM reasoning.

## Inputs and Data Sources
The CLI in `src/omnicore_ai/cli.py` accepts a task description and optional JSON configuration file. The core planner accepts a task string and optional category keyword configuration. No external data source, browser, API, or hidden dataset is used. The included example tasks are local sample inputs.

## Implementation and Outputs
`classify_task()` returns the selected category, matched terms, and confidence-like match ratio. `create_execution_plan()` builds ordered step records with IDs, descriptions, dependencies, and review requirements. `validate_execution_plan()` checks required fields, duplicate IDs, missing dependencies, and dependency cycles. The CLI serializes the result as JSON or Markdown.

## Limits and Known Issues
Keyword matching can misclassify short, ambiguous, or paraphrased requests. The match ratio is a heuristic and must not be interpreted as calibrated probability. The current project creates and validates plans only; it does not execute commands, call external agents, browse websites, access user accounts, or perform real-world actions. Human review is required before carrying out a plan.
