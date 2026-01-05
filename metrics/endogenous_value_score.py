"""
metrics/endogenous_value_score.py

Computes an endogenous value score for the Synthetic Sentience Hub.

This module:
- measures value generated internally by the system itself
- derives value from persistence, commitment, and internal pressures
- produces a scalar endogenous value score
- does not depend on external reward, utility, or goals

Endogenous value is value-for-itself, structurally defined.
"""

import time


class EndogenousValueScore:
    def __init__(self):
        self.score = 0.0
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Endogenous value is computed via compute().
        """
        pass

    def compute(
        self,
        continuity_index=None,
        irreversibility_index=None,
        valence_index=None,
    ):
        """
        Compute endogenous value score from internal metrics.

        continuity_index: scalar (0.0 - 1.0)
        irreversibility_index: scalar (0.0 - 1.0)
        valence_index: scalar (0.0 - 1.0)
        """
        values = []

        for v in (continuity_index, irreversibility_index, valence_index):
            if isinstance(v, (int, float)):
                values.append(v)

        if not values:
            return None

        # Mean internal persistence + constraint + significance
        self.score = sum(values) / len(values)

        record = {
            "endogenous_value_score": self.score,
            "components": {
                "continuity_index": continuity_index,
                "irreversibility_index": irreversibility_index,
                "valence_index": valence_index,
            },
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.score

    def snapshot(self):
        """
        Return a read-only snapshot of endogenous value state.
        """
        return {
            "endogenous_value_score": self.score,
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
#
