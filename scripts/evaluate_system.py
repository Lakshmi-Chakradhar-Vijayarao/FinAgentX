import json
from pathlib import Path
from finagentx.evaluation.metrics import (
    decision_distribution,
    volatility_separation,
    governance_entropy,
)

SIGNALS = Path("data/signals")


def load_signals(entity: str):
    file = SIGNALS / f"{entity}.jsonl"
    if not file.exists():
        return []

    with open(file) as f:
        return [json.loads(line) for line in f]


def main():
    for file in SIGNALS.glob("*.jsonl"):
        entity = file.stem
        signals = load_signals(entity)

        print(f"\n=== Evaluation: {entity} ===")
        print("Decision Distribution:", decision_distribution(signals))
        print("Volatility Separation:", round(volatility_separation(signals), 3))
        print("Governance Entropy:", round(governance_entropy(signals), 3))


if __name__ == "__main__":
    main()
