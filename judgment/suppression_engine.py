"""
judgment/suppression_engine.py

Applies suppression based on prior judgment signals.

This module:
- enforces discard judgments
- removes suppressed candidates from active flow
- tracks suppression cost
- does not decide or commit

Suppression is loss, not choice.
"""

import time


class SuppressionEngine:
    def __init__(self):
        self.suppressed_count = 0
        self.last_suppressed = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Suppression is event-driven via apply().
        """
        pass

    def apply(self, evaluated_candidates):
        """
        Suppress candidates marked as discard.
        Returns remaining active candidates.
        """
        remaining = []
        suppressed = []

        for candidate in evaluated_candidates:
            if candidate.get("judgment") == "discard":
                suppressed.append({
                    **candidate,
                    "suppressed_at": time.time(),
                })
                self.suppressed_count += 1
            else:
                remaining.append(candidate)

        self.last_suppressed = suppressed
        return remaining

    def snapshot(self):
        """
        Return a read-only snapshot of suppression state.
        """
        return {
            "suppressed_count": self.suppressed_count,
            "last_suppressed": self.last_suppressed,
        }
#
