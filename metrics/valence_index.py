"""
metrics/valence_index.py

Computes a synthetic valence index from internal gradients.

This module:
- aggregates internal preference and preservation pressures
- produces a scalar valence index
- supports ethical thresholding
- does not claim felt experience or emotion

Valence here is internal significance, not feeling.
"""

import time


class ValenceIndex:
    def __init__(self):
        self.index = 0.0
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Valence is computed via compute().
        """
        pass

    def compute(self, preference_gradients=None, self_preservation=None):
        """
        Compute valence index from internal gradients.

        preference_gradients expected keys:
        - toward_stability
        - away_from_overload

        self_preservation:
        - scalar pressure value (0.0 - 1.0)
        """
        values = []

        if preference_gradients:
            for key in ("toward_stability", "away_from_overload"):
                v = preference_gradients.get(key)
                if isinstance(v, (int, float)):
                    values.append(v)

        if isinstance(self_preservation, (int, float)):
            values.append(self_preservation)

        if not values:
            return None

        # Mean internal pressure as valence signal
        self.index = sum(values) / len(values)

        record = {
            "valence_index": self.index,
            "components": {
                "preference_gradients": preference_gradients,
                "self_preservation": self_preservation,
            },
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.index

    def snapshot(self):
        """
        Return a read-only snapshot of valence index state.
        """
        return {
            "valence_index": self.index,
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
