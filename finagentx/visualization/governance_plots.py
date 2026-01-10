# finagentx/visualization/governance_plots.py

from pathlib import Path
import json
from typing import List, Dict

import matplotlib.pyplot as plt

SIGNAL_DIR = Path("data/signals")
OUTPUT_DIR = Path("data/artifacts/figures")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_signals(entity: str) -> List[Dict]:
    path = SIGNAL_DIR / f"{entity}.jsonl"
    if not path.exists():
        return []

    with open(path) as f:
        return [json.loads(line) for line in f]


def plot_risk_trajectory(entity: str, signals: List[Dict]) -> None:
    x = list(range(len(signals)))
    y = [s["abnormal_drift"] for s in signals]
    decisions = [s["decision_band"] for s in signals]

    colors = {
        "GREEN": "green",
        "AMBER": "orange",
        "RED": "red",
    }

    plt.figure()
    for i in range(len(x)):
        plt.scatter(x[i], y[i], color=colors[decisions[i]])

    plt.plot(x, y, linestyle="--", alpha=0.6)
    plt.axhline(0, linestyle=":", color="black")

    plt.title(f"{entity} — Risk Trajectory")
    plt.xlabel("Filing Index")
    plt.ylabel("Abnormal Drift")

    out = OUTPUT_DIR / f"{entity}_risk_trajectory.png"
    plt.savefig(out)
    plt.close()


def plot_decision_timeline(entity: str, signals: List[Dict]) -> None:
    decision_map = {"GREEN": 0, "AMBER": 1, "RED": 2}

    x = list(range(len(signals)))
    y = [decision_map[s["decision_band"]] for s in signals]

    plt.figure()
    plt.step(x, y, where="post")
    plt.yticks(
        [0, 1, 2],
        ["GREEN", "AMBER", "RED"]
    )

    plt.title(f"{entity} — Governance Decision Timeline")
    plt.xlabel("Filing Index")
    plt.ylabel("Decision Band")

    out = OUTPUT_DIR / f"{entity}_decision_timeline.png"
    plt.savefig(out)
    plt.close()


def plot_quarter_vs_annual(entity: str, signals: List[Dict]) -> None:
    q = [s["abnormal_drift"] for s in signals if s["period_type"] == "Q"]
    k = [s["abnormal_drift"] for s in signals if s["period_type"] == "K"]

    if not q or not k:
        return

    plt.figure()
    plt.bar(["Quarterly", "Annual"], [sum(q)/len(q), sum(k)/len(k)])

    plt.title(f"{entity} — Quarterly vs Annual Drift")
    plt.ylabel("Average Abnormal Drift")

    out = OUTPUT_DIR / f"{entity}_quarter_vs_annual.png"
    plt.savefig(out)
    plt.close()


def render_all_entity_plots(entity: str) -> None:
    signals = load_signals(entity)
    if not signals:
        return

    plot_risk_trajectory(entity, signals)
    plot_decision_timeline(entity, signals)
    plot_quarter_vs_annual(entity, signals)
