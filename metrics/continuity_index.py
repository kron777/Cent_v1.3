"""
metrics/continuity_index.py

Computes an operational continuity index over time.

This module:
- quantifies uninterrupted operation
- incorporates detected discontinuities
- produces a scalar continuity index
- does not claim identity, selfhood, or subject persistence

Continuity here is operational, not experiential.
"""

import time


class ContinuityIndex:
    def __init__(self):
        self.index = 1.0
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Continuity is computed via compute().
        """
        pass

    def compute(self, continuity_snapshot):
        """
        Compute continuity index from continuity tracker snapshot.

        continuity_snapshot expected keys:
        - tick_count
        - discontinuities
        """
        if not continuity_snapshot:
            return None

        discontinuities = continuity_snapshot.get("discontinuities", [])
        tick_count = max(1, continuity_snapshot.get("tick_count", 1))

        # Penalize continuity based on frequency of breaks
        penalty = min(1.0, len(discontinuities) / tick_count)
        self.index = max(0.0, 1.0 - penalty)

        record = {
            "continuity_index": self.index,
            "discontinuities": len(discontinuities),
            "tick_count": tick_count,
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.index

    def snapshot(self):
        """
        Return a read-only snapshot of continuity index state.
        """
        return {
            "continuity_index": self.index,
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
#
