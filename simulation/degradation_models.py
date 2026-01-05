"""
simulation/degradation_models.py

Models long-term degradation of system components.

This module:
- simulates gradual wear and fatigue
- applies degradation curves over time
- supports long-horizon testing
- does not induce real damage

Degradation is time made visible.
"""

import time


class DegradationModels:
    def __init__(self):
        self.models = []
        self.last_applied = None
        self.application_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Degradation is applied via apply().
        """
        pass

    def apply(self, target_state, rate=0.01):
        """
        Apply degradation to a target state.

        target_state: dict representing system or world state
        rate: degradation rate per application
        """
        if target_state is None:
            return None

        degraded = dict(target_state)

        for key, value in degraded.items():
            if isinstance(value, (int, float)):
                degraded[key] = max(0.0, value - rate)

        record = {
            "applied_at": time.time(),
            "rate": rate,
            "before": target_state,
            "after": degraded,
        }

        self.models.append(record)
        self.last_applied = record
        self.application_count += 1
        return degraded

    def snapshot(self):
        """
        Return a read-only snapshot of degradation model state.
        """
        return {
            "application_count": self.application_count,
            "last_applied": self.last_applied,
        }
#
