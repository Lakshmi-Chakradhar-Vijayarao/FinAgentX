import numpy as np
import joblib
from pathlib import Path


class RiskModel:
    """
    Linear risk exposure estimator.
    Input: numeric feature vector ONLY.
    Output: risk score in [0, 1].
    """

    def __init__(self):
        self.weights = None

    def load(self, model_path: Path):
        data = joblib.load(model_path)
        self.weights = np.array(data["weights"], dtype=float)

    def predict(self, features: np.ndarray) -> float:
        if self.weights is None:
            raise RuntimeError("RiskModel not loaded")

        x = np.asarray(features, dtype=float)

        if x.shape[0] != self.weights.shape[0]:
            raise ValueError(
                f"Feature length mismatch: expected {self.weights.shape[0]}, got {x.shape[0]}"
            )

        raw = float(np.dot(self.weights, x))

        # 🔒 NUMERICAL SAFETY (VP-grade)
        raw = np.clip(raw, -20.0, 20.0)

        score = 1.0 / (1.0 + np.exp(-raw))
        return score
