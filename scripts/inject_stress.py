from pathlib import Path
from finagentx.features.disclosure_features import compute_risk_keyword_density

BASE_FILE = Path("data/fixtures/demo_submission.txt")
OUT_DIR = Path("data/fixtures")
OUT_DIR.mkdir(parents=True, exist_ok=True)

CHUNK_SIZE = 1500

MODERATE_STRESS = """
[STRESS SCENARIO – MODERATE]

The Company has experienced increased exposure to credit risk due to tightening
financial conditions. Market volatility and interest rate fluctuations may
adversely affect liquidity and funding costs.
"""

SEVERE_STRESS = """
[STRESS SCENARIO – SEVERE]

The Company faces significant liquidity pressure driven by adverse macroeconomic
conditions. Credit deterioration across counterparties has increased default
risk. Prolonged market volatility and reduced capital adequacy may impair
obligations.
"""

def chunk_text(text: str, size: int):
    return [text[i:i + size] for i in range(0, len(text), size)]

def choose_chunk(chunks):
    scored = []
    for idx, chunk in enumerate(chunks):
        score = len(chunk) + 500 * compute_risk_keyword_density(chunk)
        scored.append((score, idx))
    scored.sort(reverse=True)
    return scored[0][1]

base_text = BASE_FILE.read_text()
chunks = chunk_text(base_text, CHUNK_SIZE)

target_idx = choose_chunk(chunks)
print(f"Injecting stress into chunk #{target_idx}")

def inject(chunks, idx, stress):
    chunks[idx] += "\n\n" + stress
    return "".join(chunks)

(Path("data/fixtures/moderate_stress.txt")).write_text(
    inject(chunks.copy(), target_idx, MODERATE_STRESS)
)

(Path("data/fixtures/severe_stress.txt")).write_text(
    inject(chunks.copy(), target_idx, SEVERE_STRESS)
)

print("✅ Stress fixtures generated.")
