from pathlib import Path

RAW = Path("data/inputs")
OUT = Path("data/inputs")
OUT.mkdir(parents=True, exist_ok=True)

for txt in RAW.rglob("*.txt"):
    content = txt.read_text(errors="ignore")
    clean = " ".join(content.split())
    out = OUT / txt.name
    out.write_text(clean)

print("✅ Input data normalized.")
