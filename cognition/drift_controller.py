"""
cognition/drift_controller.py

Controls attentional drift within the synthetic stream of thought.

This module:
- tracks focus stability
- introduces gradual drift
- prevents pathological fixation
- does not select or discard thoughts

Drift is guidance, not control.
"""

import random
import time


class DriftController:
    def __init__(self, stability=0.7):
        """
        stability: higher values resist drift (0.0 - 1.0)
        """
        self.stability = max(0.0, min(1.0, stability))
        self.current_focus = None
        self.last_update = time.time()

    def tick(self, dt):
        """
        Update internal drift state.
        """
        self.last_update = time.time()

    def apply(self, mapped_candidates):
        """
        Apply drift bias to relevance scores.
        """
        if not mapped_candidates:
            return mapped_candidates

        drifted = []

        for candidate in mapped_candidates:
            drift = (1.0 - self.stability) * random.random()
            adjusted = {
                **candidate,
                "drifted_relevance": max(0.0, candidate["relevance"] - drift),
            }
            drifted.append(adjusted)

        return drifted

    def stabilize(self, focus_token):
        """
        Encourage temporary focus around a specific token.
        """
        self.current_focus = focus_token

    def snapshot(self):
        """
        Return a read-only snapshot of drift state.
        """
        return {
            "stability": self.stability,
            "current_focus": self.current_focus,
            "last_update": self.last_update,
        }
#
