"""
decision/regret_model.py

Models synthetic regret arising from past commitments.

This module:
- evaluates outcomes of commitments
- generates regret signals when outcomes degrade
- influences future decision pressure
- does not reverse decisions

Regret is informational, not corrective.
"""

import time


class RegretModel:
    def __init__(self):
        self.regret_events = []
        self.last_regret = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Regret is evaluated via evaluate().
        """
        pass

    def evaluate(self, commitment, outcome_quality=None):
        """
        Evaluate regret based on outcome quality.

        outcome_quality: float in range [0.0, 1.0]
        Lower values indicate worse outcomes.
        """
        if commitment is None or outcome_quality is None:
            return None

        regret_level = max(0.0, 1.0 - outcome_quality)

        regret = {
            "commitment": commitment,
            "outcome_quality": outcome_quality,
            "regret_level": regret_level,
            "evaluated_at": time.time(),
        }

        self.regret_events.append(regret)
        self.last_regret = regret
        return regret

    def snapshot(self):
        """
        Return a read-only snapshot of regret state.
        """
        return {
            "last_regret": self.last_regret,
            "regret_events": self.regret_events,
        }
#
