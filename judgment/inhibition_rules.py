"""
judgment/inhibition_rules.py

Defines inhibition rules for cognitive restraint.

This module:
- enforces limits on internal activity
- inhibits over-generation or overload
- protects system stability
- does not delete or decide

Inhibition is restraint, not rejection.
"""

import time


class InhibitionRules:
    def __init__(self, max_active_candidates=5):
        """
        max_active_candidates: upper bound on active cognitive load
        """
        self.max_active_candidates = max_active_candidates
        self.inhibition_count = 0
        self.last_inhibition = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Inhibition is applied via apply().
        """
        pass

    def apply(self, candidates):
        """
        Apply inhibition if cognitive load exceeds limits.
        """
        if candidates is None:
            return candidates

        inhibited = candidates

        if len(candidates) > self.max_active_candidates:
            # Soft inhibition: trim lowest relevance
            sorted_candidates = sorted(
                candidates,
                key=lambda c: c.get("drifted_relevance", c.get("relevance", 0.0)),
                reverse=True,
            )

            inhibited = sorted_candidates[: self.max_active_candidates]

            self.inhibition_count += 1
            self.last_inhibition = {
                "timestamp": time.time(),
                "before": len(candidates),
                "after": len(inhibited),
            }

        return inhibited

    def snapshot(self):
        """
        Return a read-only snapshot of inhibition state.
        """
        return {
            "max_active_candidates": self.max_active_candidates,
            "inhibition_count": self.inhibition_count,
            "last_inhibition": self.last_inhibition,
        }
#
