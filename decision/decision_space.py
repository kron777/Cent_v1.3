"""
decision/decision_space.py

Defines the space in which decisions may occur.

This module:
- receives inhibited, evaluated candidates
- maintains a bounded decision field
- tracks unresolved options
- does not choose or commit

Decision space is readiness, not action.
"""

import time


class DecisionSpace:
    def __init__(self, max_options=3):
        """
        max_options: maximum number of candidates allowed in decision space
        """
        self.max_options = max_options
        self.active_options = []
        self.last_update = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Decision space updates occur via update().
        """
        pass

    def update(self, candidates):
        """
        Populate the decision space from incoming candidates.
        """
        if not candidates:
            self.active_options = []
            return self.active_options

        # Sort by relevance, highest first
        sorted_candidates = sorted(
            candidates,
            key=lambda c: c.get("drifted_relevance", c.get("relevance", 0.0)),
            reverse=True,
        )

        # Limit to max options
        self.active_options = sorted_candidates[: self.max_options]
        self.last_update = time.time()

        return self.active_options

    def snapshot(self):
        """
        Return a read-only snapshot of the decision space.
        """
        return {
            "max_options": self.max_options,
            "active_options": self.active_options,
            "last_update": self.last_update,
        }
#
