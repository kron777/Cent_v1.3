"""
metrics/irreversibility_index.py

Computes an irreversibility index for the Synthetic Sentience Hub.

This module:
- measures the degree to which past states constrain future states
- tracks commitments, path locking, and historical constraints
- produces a scalar irreversibility index
- does not claim narrative, regret, or consciousness

Irreversibility here is structural, not experiential.
"""

import time


class IrreversibilityIndex:
    def __init__(self):
        self.index = 0.0
        self.history = []
        self.last_computed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Irreversibility is computed via compute().
        """
        pass

    def compute(
        self,
        commitments=None,
        path_locks=None,
        historical_constraints=None,
    ):
        """
        Compute irreversibility index from structural signals.

        commitments: list or scalar representing active commitments
        path_locks: list or scalar representing locked trajectories
        historical_constraints: list or scalar representing bound history
        """
        values = []

        for source in (commitments, path_locks, historical_constraints):
            if isinstance(source, (int, float)):
                values.append(source)
            elif isinstance(source, (list, dict)):
                values.append(min(1.0, len(source) * 0.1))

        if not values:
            return None

        # Mean structural constraint as irreversibility signal
        self.index = min(1.0, sum(values) / len(values))

        record = {
            "irreversibility_index": self.index,
            "components": {
                "commitments": commitments,
                "path_locks": path_locks,
                "historical_constraints": historical_constraints,
            },
            "computed_at": time.time(),
        }

        self.history.append(record)
        self.last_computed = record["computed_at"]
        return self.index

    def snapshot(self):
        """
        Return a read-only snapshot of irreversibility index state.
        """
        return {
            "irreversibility_index": self.index,
            "history_length": len(self.history),
            "last_computed": self.last_computed,
        }
#
