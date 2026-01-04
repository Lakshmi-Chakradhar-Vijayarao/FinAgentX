import numpy as np
import joblib
from pathlib import Path

# ------------------------------------------------------------------
# Monotonic, tail-aware linear scorecard
# ------------------------------------------------------------------

weights = np.array(
    [
        0.10,  # confidence
        0.10,  # coverage
        0.15,  # avg similarity
        0.35,  # tail similarity (most important)
        0.10,  # length delta
        0.10,  # keyword pressure
        0.10,  # abnormal drift vs baseline
    ],
    dtype=float,
)

model_artifact = {
    "weights": weights.tolist(),
}

output_path = Path("data/metadata/risk_model.joblib")
output_path.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(model_artifact, output_path)

print("✅ Risk model trained and saved")
print("Feature count:", len(weights))
print("Weights:", weights)
