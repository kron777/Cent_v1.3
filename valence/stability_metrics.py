"""
valence/stability_metrics.py

Computes stability-related metrics for synthetic valence.

This module:
- derives scalar metrics from internal state
- tracks trends over time
- exposes gradients for decision pressure
- does not assign meaning or goals

Metrics are signals, not values.
"""

import time


class StabilityMetrics:
    def __init__(self):
        self.metrics = {
            "stability_index": 1.0,
            "load_index": 0.0,
        }
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Metrics are computed via compute().
        """
        pass

    def compute(self, internal_state):
        """
        Compute stability metrics from internal state.
        """
        if internal_state is None:
            return None

        stability = internal_state.get("stability", 1.0)
        load = internal_state.get("load", 0.0)

        # Normalize and expose as indices
        self.metrics = {
            "stability_index": max(0.0, min(1.0, stability)),
            "load_index": max(0.0, min(1.0, load)),
        }

        record = {
            "metrics": dict(self.metrics),
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.metrics

    def snapshot(self):
        """
        Return a read-only snapshot of stability metrics.
        """
        return {
            "metrics": dict(self.metrics),
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
#
