# Verification Report

Run these checks in the project environment; this file does not claim they have already passed.

1. `python verification/readiness_audit.py`
2. `python verification/security_audit.py`
3. `PYTHONPATH=src pytest -q`
4. `opengap validate -d .`

No external framework export or visa is claimed.
