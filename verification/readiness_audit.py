from pathlib import Path
import yaml
root = Path(__file__).resolve().parents[1]
data = yaml.safe_load((root / "agent.yaml").read_text())
assert data["spec_version"] == "0.1.0" and data["version"]
for name in data["tools"]:
    assert (root / "tools" / f"{name}.yaml").is_file(), name
for name in data["skills"]:
    assert (root / "skills" / name / "SKILL.md").is_file(), name
assert (root / "SOUL.md").is_file() and (root / "EXPLAINABILITY.md").is_file()
print("OmniCore readiness audit passed.")
