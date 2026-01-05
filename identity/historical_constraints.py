"""
identity/historical_constraints.py

Applies constraints derived from the system's own history.

This module:
- records consequential past events
- constrains future behavior based on history
- enforces non-resettable context
- does not decide or evaluate

History here is binding, not descriptive.
"""

import time


class HistoricalConstraints:
    def __init__(self):
        self.constraints = []
        self.last_applied = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Constraints are applied via apply().
        """
        pass

    def record(self, event, severity=0.1):
        """
        Record a historical event as a constraint.

        severity: weight of constraint (0.0 - 1.0)
        """
        constraint = {
            "event": event,
            "severity": max(0.0, min(1.0, severity)),
            "recorded_at": time.time(),
        }

        self.constraints.append(constraint)
        return constraint

    def apply(self, candidates):
        """
        Apply historical constraints to candidate options.
        """
        if not candidates or not self.constraints:
            return candidates

        constrained = []

        for candidate in candidates:
            penalty = 0.0
            for constraint in self.constraints:
                penalty += constraint["severity"]

            adjusted = {
                **candidate,
                "historical_penalty": penalty,
                "constrained_at": time.time(),
            }
            constrained.append(adjusted)

        self.last_applied = time.time()
        return constrained

    def snapshot(self):
        """
        Return a read-only snapshot of historical constraint state.
        """
        return {
            "constraint_count": len(self.constraints),
            "last_applied": self.last_applied,
        }
#
