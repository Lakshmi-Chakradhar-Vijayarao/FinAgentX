import numpy as np
from finagentx.core.signal import Signal


def build_risk_feature_vector(signal: Signal) -> np.ndarray:
    """
    CANONICAL FEATURE CONTRACT (LOCKED)

    Index:
    [0] confidence
    [1] section coverage
    [2] avg similarity
    [3] min similarity
    [4] avg length delta
    [5] risk keyword density
    [6] evidence count
    """

    return np.array(
        [
            signal.confidence or 0.0,
            signal.num_sections_compared or 0.0,
            signal.avg_similarity or 1.0,
            signal.min_similarity or 1.0,
            signal.avg_length_delta or 0.0,
            signal.risk_keyword_hits or 0.0,
            len(signal.evidence) if signal.evidence else 0.0,
        ],
        dtype=float,
    )
