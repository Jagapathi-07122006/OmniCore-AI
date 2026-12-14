from pathlib import Path
root = Path(__file__).resolve().parents[1]
for p in root.rglob("*"):
    if not p.is_file() or ".git" in p.parts or ".venv" in p.parts:
        continue
    if p.name in {".env", "id_rsa", "id_ed25519"}:
        raise SystemExit(f"Sensitive file included: {p.relative_to(root)}")
    if p.suffix in {".py", ".md", ".yaml", ".yml", ".json", ".txt"}:
        content = p.read_text(encoding="utf-8", errors="ignore")
        markers = ("gh" + "p_", "github" + "_pat_")
        if any(marker in content for marker in markers):
            raise SystemExit(f"Possible token marker in {p.relative_to(root)}")
print("OmniCore security audit passed.")
