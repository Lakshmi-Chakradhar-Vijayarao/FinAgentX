from finagentx.visualization.governance_plots import render_all_entity_plots
from pathlib import Path

SIGNAL_DIR = Path("data/signals")


def main():
    if not SIGNAL_DIR.exists():
        print("❌ No signals directory found. Run pipeline first.")
        return

    entities = [p.stem for p in SIGNAL_DIR.glob("*.jsonl")]

    if not entities:
        print("❌ No signal files found. Run pipeline first.")
        return

    print("📊 Rendering governance visualizations...\n")

    for entity in entities:
        print(f"→ {entity}")
        render_all_entity_plots(entity)

    print("\n✅ All visualizations generated.")
    print("📁 Output: data/artifacts/figures/")


if __name__ == "__main__":
    main()
