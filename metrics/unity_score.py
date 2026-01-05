"""
metrics/unity_score.py

Computes a unity score across system subsystems.

This module:
- aggregates signals from cognition, identity, memory, and valence
- computes a coherence score
- exposes trends over time
- does not claim experiential unity

Unity here is structural coherence, not phenomenal oneness.
"""

import time


class UnityScore:
    def __init__(self):
        self.score = 0.0
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Unity is computed via compute().
        """
        pass

    def compute(self, signals):
        """
        Compute unity score from subsystem signals.

        signals: dict with scalar indicators (0.0 - 1.0)
        """
        if not signals:
            return None

        # Average coherence across available signals
        values = [
            v for v in signals.values()
            if isinstance(v, (int, float))
        ]

        if not values:
            return None

        self.score = sum(values) / len(values)

        record = {
            "score": self.score,
            "signals": dict(signals),
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.score

    def snapshot(self):
        """
        Return a read-only snapshot of unity score state.
        """
        return {
            "score": self.score,
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
#
