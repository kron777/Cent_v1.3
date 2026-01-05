"""
valence/preference_gradients.py

Derives preference gradients from stability metrics.

This module:
- converts metrics into directional preference signals
- biases cognition and decision pressure
- remains internal and non-goal-driven
- does not select or optimize

Preference is inclination, not desire.
"""

import time


class PreferenceGradients:
    def __init__(self):
        self.gradients = {
            "toward_stability": 0.0,
            "away_from_overload": 0.0,
        }
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Gradients are computed via compute().
        """
        pass

    def compute(self, stability_metrics):
        """
        Compute preference gradients from stability metrics.
        """
        if stability_metrics is None:
            return None

        stability = stability_metrics.get("stability_index", 1.0)
        load = stability_metrics.get("load_index", 0.0)

        # Gradients express pressure direction, not magnitude of reward
        self.gradients = {
            "toward_stability": max(0.0, 1.0 - stability),
            "away_from_overload": max(0.0, load),
        }

        record = {
            "gradients": dict(self.gradients),
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.gradients

    def snapshot(self):
        """
        Return a read-only snapshot of preference gradient state.
        """
        return {
            "gradients": dict(self.gradients),
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
#
