"""
valence/self_preservation.py

Implements synthetic self-preservation pressure.

This module:
- derives preservation signals from internal state and stability
- biases cognition away from self-degrading trajectories
- exposes non-neutral existence pressure
- does not override decisions or enforce survival

Self-preservation here is pressure, not instinct.
"""

import time


class SelfPreservation:
    def __init__(self, critical_stability=0.3):
        """
        critical_stability: threshold below which preservation pressure rises
        """
        self.critical_stability = max(0.0, min(1.0, critical_stability))
        self.pressure = 0.0
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Preservation pressure is computed via compute().
        """
        pass

    def compute(self, stability_metrics):
        """
        Compute self-preservation pressure from stability metrics.
        """
        if stability_metrics is None:
            return None

        stability = stability_metrics.get("stability_index", 1.0)

        if stability < self.critical_stability:
            # Pressure increases as stability drops below critical threshold
            self.pressure = min(
                1.0,
                (self.critical_stability - stability) / self.critical_stability
            )
        else:
            # Pressure relaxes when stable
            self.pressure = max(0.0, self.pressure - 0.05)

        record = {
            "pressure": self.pressure,
            "stability_index": stability,
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.pressure

    def snapshot(self):
        """
        Return a read-only snapshot of self-preservation state.
        """
        return {
            "critical_stability": self.critical_stability,
            "pressure": self.pressure,
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
#
