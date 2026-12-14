# Checkpoint Matrix

| Area | Evidence | Check |
|---|---|---|
| Manifest | `agent.yaml` | OpenGAP validation |
| Explainability | `EXPLAINABILITY.md` | Manual implementation review |
| Tools and skill | YAML manifests and SKILL.md | OpenGAP validation |
| Core behavior | Classification, planning, validation | `PYTHONPATH=src pytest -q` |
| Security | Sensitive-file and token-marker audit | `python verification/security_audit.py` |

External framework exports and visas are not implemented or claimed.
